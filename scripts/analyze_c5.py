#!/usr/bin/env python3
"""Reproducible descriptive and cross-sectional analysis of public SIAPS C5 data.

All five retrieved periods are described separately. Because the official C5
methodology changed in June 2026 and the Q2/2026 reference period overlaps that
change, no longitudinal trend or time-interaction inference is performed.
The income association is an exploratory cross-sectional analysis of the
currently published 2026Q2 aggregate classification, stratified by eSF/eAP.
No patient-level data are used.
"""

from __future__ import annotations

import hashlib
import json
import sys
import warnings
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
C5_FILE = ROOT / "data/processed/c5_municipio_quadrimestre.csv"
C5_MANIFEST = ROOT / "data/metadata/siaps_c5_manifest.json"
COVARIATES_FILE = ROOT / "data/processed/ibge_municipal_covariates_2022.csv"
RESULTS_DIR = ROOT / "results"
FIGURES_DIR = ROOT / "figures"

PERIODS = ("2025Q1", "2025Q2", "2025Q3", "2026Q1", "2026Q2")
PRIMARY_PERIOD = "2026Q2"
TEAM_TYPES = ("eSF", "eAP")
CLASSIFICATIONS = ("Regular", "Suficiente", "Bom", "Ótimo")
OUTCOME_CLASS = "Ótimo"
MIN_MUNICIPALITIES_FOR_MODEL = 30

# This municipality was created after the 2022 Census. It remains in public C5
# descriptive summaries but has no separate 2022 municipal covariates.
POST_CENSUS_MUNICIPALITIES = {
    "5101837": {
        "municipality_name": "Boa Esperança do Norte - MT",
        "uf": "MT",
        "region": "Centro-Oeste",
    },
}

C5_REQUIRED = {
    "municipality_ibge_code", "municipality_name", "uf", "region",
    "quadrimester", "team_type", "classification", "team_count",
}
COVARIATE_REQUIRED = {
    "municipality_ibge_code", "municipality_name", "uf", "region",
    "population_resident_2022",
    "median_household_income_pc_2022_brl_nominal",
    "mean_household_income_pc_2022_brl_nominal",
}


class AnalysisError(RuntimeError):
    """Raised when public aggregate data are not fit for the planned analysis."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_frames(
    c5: pd.DataFrame,
    cov: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Validate C5 aggregates and the one-row-per-municipality IBGE table."""
    c5 = c5.copy()
    cov = cov.copy()
    missing_c5 = C5_REQUIRED - set(c5.columns)
    if missing_c5:
        raise AnalysisError(f"C5 dataset is missing columns: {sorted(missing_c5)}")
    missing_cov = COVARIATE_REQUIRED - set(cov.columns)
    if missing_cov:
        raise AnalysisError(f"IBGE covariate table is missing columns: {sorted(missing_cov)}")

    for frame, name in ((c5, "C5"), (cov, "IBGE")):
        frame["municipality_ibge_code"] = (
            frame["municipality_ibge_code"].astype("string").str.strip()
        )
        codes = frame["municipality_ibge_code"]
        if codes.isna().any() or not codes.str.fullmatch(r"\d{7}").all():
            raise AnalysisError(f"{name} contains invalid seven-digit municipal IBGE codes.")

    if cov["municipality_ibge_code"].duplicated().any():
        raise AnalysisError("IBGE covariate table contains duplicate municipal codes.")

    c5["team_count"] = pd.to_numeric(c5["team_count"], errors="coerce")
    if (
        c5["team_count"].isna().any()
        or (c5["team_count"] < 0).any()
        or (c5["team_count"] % 1 != 0).any()
    ):
        raise AnalysisError("C5 team_count must contain non-negative integer counts.")
    c5["team_count"] = c5["team_count"].astype("int64")

    if not set(c5["classification"]).issubset(CLASSIFICATIONS):
        invalid = sorted(set(c5["classification"]) - set(CLASSIFICATIONS))
        raise AnalysisError(f"Unexpected C5 classifications: {invalid}")
    if not set(c5["team_type"]).issubset(TEAM_TYPES):
        invalid = sorted(set(c5["team_type"]) - set(TEAM_TYPES))
        raise AnalysisError(f"Unexpected C5 team types: {invalid}")
    if not set(c5["quadrimester"]).issubset(PERIODS):
        invalid = sorted(set(c5["quadrimester"]) - set(PERIODS))
        raise AnalysisError(f"Unexpected or unplanned C5 quadrimesters: {invalid}")

    metadata_columns = ["municipality_ibge_code", "municipality_name", "uf", "region"]
    metadata = c5[metadata_columns].drop_duplicates()
    if metadata["municipality_ibge_code"].duplicated().any():
        raise AnalysisError("C5 municipal metadata are inconsistent within municipality codes.")

    cov_metadata = cov[metadata_columns]
    checked = metadata.merge(
        cov_metadata,
        on="municipality_ibge_code",
        how="left",
        validate="one_to_one",
        suffixes=("_c5", "_ibge"),
        indicator=True,
    )
    missing = checked[checked["_merge"] == "left_only"]
    for row in missing.to_dict("records"):
        code = str(row["municipality_ibge_code"])
        expected = POST_CENSUS_MUNICIPALITIES.get(code)
        if expected is None:
            raise AnalysisError(
                f"C5 municipal code {code} has no 2022 covariates and is not a "
                "verified post-2022 municipality."
            )
        for column in ("municipality_name", "uf", "region"):
            if row.get(f"{column}_c5") != expected[column]:
                raise AnalysisError(
                    f"Post-2022 municipality {code} has unexpected {column}: "
                    f"{row.get(f'{column}_c5')!r}"
                )

    matched = checked[checked["_merge"] == "both"]
    for column in ("municipality_name", "uf", "region"):
        if (matched[f"{column}_c5"] != matched[f"{column}_ibge"]).any():
            raise AnalysisError(
                f"C5 and IBGE {column} values disagree for one or more municipalities."
            )

    key_columns = [
        "municipality_ibge_code", "quadrimester", "team_type", "classification"
    ]
    if c5.duplicated(key_columns).any():
        raise AnalysisError("Duplicate C5 aggregate keys detected.")

    groups = c5.groupby(
        ["municipality_ibge_code", "quadrimester", "team_type"],
        observed=True,
    )["classification"].agg(lambda values: set(values))
    incomplete = groups[groups.map(lambda value: value != set(CLASSIFICATIONS))]
    if not incomplete.empty:
        raise AnalysisError(
            "At least one municipal-period-team-type group does not contain all four "
            f"C5 classes: {incomplete.index[:10].tolist()}"
        )

    totals = c5.groupby(
        ["municipality_ibge_code", "quadrimester", "team_type"],
        observed=True,
    )["team_count"].sum()
    if (totals <= 0).any():
        raise AnalysisError("C5 includes a group with no classified teams.")

    numeric_covariates = [
        "population_resident_2022",
        "median_household_income_pc_2022_brl_nominal",
        "mean_household_income_pc_2022_brl_nominal",
    ]
    for column in numeric_covariates:
        cov[column] = pd.to_numeric(cov[column], errors="coerce")
        if cov[column].isna().any() or (cov[column] < 0).any():
            raise AnalysisError(f"IBGE covariate {column} contains missing or negative values.")
    if (cov["population_resident_2022"] <= 0).any():
        raise AnalysisError("IBGE population must be strictly positive.")

    for output_col, source_col in (
        ("income_median_z", "median_household_income_pc_2022_brl_nominal"),
        ("income_mean_z", "mean_household_income_pc_2022_brl_nominal"),
    ):
        sd = float(cov[source_col].std(ddof=0))
        if not np.isfinite(sd) or sd <= 0:
            raise AnalysisError(f"IBGE covariate {source_col} has no variation.")
        cov[output_col] = (cov[source_col] - cov[source_col].mean()) / sd

    cov["log_population_2022"] = np.log(cov["population_resident_2022"])
    return c5, cov


def verify_source_integrity(root: Path = ROOT) -> dict[str, Any]:
    """Verify processed inputs, source manifests and every retained raw source file."""
    metadata = root / "data" / "metadata"
    processed = root / "data" / "processed"
    raw = root / "data" / "raw"

    def read_manifest(filename: str) -> dict[str, Any]:
        path = metadata / filename
        if not path.is_file():
            raise AnalysisError(f"Required source manifest is missing: {path}")
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise AnalysisError(f"Cannot read source manifest {path.name}: {exc}") from exc
        if not isinstance(payload, dict):
            raise AnalysisError(f"Source manifest {path.name} must contain a JSON object.")
        return payload

    def verify_file(path: Path, expected_hash: str, expected_bytes: int | None = None) -> None:
        if not path.is_file():
            raise AnalysisError(f"Retained source file is missing: {path.relative_to(root)}")
        if not expected_hash or sha256_file(path) != expected_hash:
            raise AnalysisError(f"SHA-256 mismatch: {path.relative_to(root)}")
        if expected_bytes is not None and path.stat().st_size != int(expected_bytes):
            raise AnalysisError(f"File-size mismatch: {path.relative_to(root)}")

    c5_manifest = read_manifest("siaps_c5_manifest.json")
    c5_path = processed / "c5_municipio_quadrimestre.csv"
    if c5_manifest.get("processed_file") != c5_path.name:
        raise AnalysisError("SIAPS manifest points to a different processed C5 filename.")
    verify_file(c5_path, c5_manifest.get("processed_sha256", ""))
    if c5_manifest.get("person_level_data") is not False:
        raise AnalysisError("SIAPS manifest does not confirm aggregate-only person-level scope.")
    if c5_manifest.get("team_identifiers_included") is not False:
        raise AnalysisError("SIAPS manifest does not confirm that team identifiers are excluded.")
    manifest_periods = c5_manifest.get("periods", [])
    if [item.get("quadrimester") for item in manifest_periods] != list(PERIODS):
        raise AnalysisError("SIAPS manifest does not contain the five expected quadrimesters in order.")
    for item in manifest_periods:
        if item.get("states_requested") != 27 or item.get("states_responded") != 27:
            raise AnalysisError(f"Incomplete SIAPS UF coverage for {item.get('quadrimester')}.")
    raw_files = c5_manifest.get("raw_files", [])
    if len(raw_files) != 135:
        raise AnalysisError(f"Expected 135 retained raw SIAPS files; found {len(raw_files)}.")
    for item in raw_files:
        filename = item.get("filename", "")
        if not filename or Path(filename).name != filename:
            raise AnalysisError("Invalid raw filename in SIAPS manifest.")
        verify_file(raw / filename, item.get("sha256", ""), item.get("bytes"))

    cov_manifest = read_manifest("ibge_municipal_covariates_2022.json")
    cov_path = processed / "ibge_municipal_covariates_2022.csv"
    if cov_manifest.get("output_file") != cov_path.name:
        raise AnalysisError("IBGE covariate manifest points to a different processed filename.")
    verify_file(cov_path, cov_manifest.get("output_sha256", ""))

    for manifest_name, processed_name in (
        ("ibge_municipal_household_income_2022.json", "ibge_municipal_household_income_2022.csv"),
        ("ibge_municipal_population_2022.json", "ibge_municipal_population_2022.csv"),
    ):
        source_manifest = read_manifest(manifest_name)
        if source_manifest.get("processed_csv_file") != processed_name:
            raise AnalysisError(f"{manifest_name} points to a different processed filename.")
        verify_file(
            processed / processed_name,
            source_manifest.get("processed_csv_sha256", ""),
        )
        raw_name = source_manifest.get("raw_json_file", "")
        if not raw_name or Path(raw_name).name != raw_name:
            raise AnalysisError(f"{manifest_name} contains an invalid raw filename.")
        verify_file(raw / raw_name, source_manifest.get("raw_json_sha256", ""))

    return {
        "c5_sha256": c5_manifest["processed_sha256"],
        "c5_rows_expected": int(c5_manifest["processed_rows"]),
        "c5_raw_files_verified": len(raw_files),
        "ibge_covariates_sha256": cov_manifest["output_sha256"],
        "ibge_covariate_rows_expected": int(cov_manifest["municipal_rows"]),
        "aggregate_only": True,
        "periods": list(PERIODS),
    }


def load_and_validate_inputs(
    c5_path: Path = C5_FILE,
    covariates_path: Path = COVARIATES_FILE,
) -> tuple[pd.DataFrame, pd.DataFrame, dict[str, Any]]:
    if not c5_path.is_file():
        raise FileNotFoundError(f"Validated SIAPS C5 dataset is missing: {c5_path}")
    if not covariates_path.is_file():
        raise FileNotFoundError(f"IBGE covariate table is missing: {covariates_path}")
    if c5_path.resolve() != C5_FILE.resolve() or covariates_path.resolve() != COVARIATES_FILE.resolve():
        raise AnalysisError("Custom input paths are not supported with the repository source manifests.")
    provenance = verify_source_integrity(ROOT)
    c5 = pd.read_csv(c5_path, dtype={"municipality_ibge_code": "string"})
    cov = pd.read_csv(covariates_path, dtype={"municipality_ibge_code": "string"})
    if len(c5) != provenance["c5_rows_expected"]:
        raise AnalysisError("Processed C5 row count differs from its source manifest.")
    if len(cov) != provenance["ibge_covariate_rows_expected"]:
        raise AnalysisError("Processed IBGE covariate row count differs from its source manifest.")
    validated_c5, validated_cov = validate_frames(c5, cov)
    return validated_c5, validated_cov, provenance


def build_analysis_frame(c5: pd.DataFrame, cov: pd.DataFrame) -> pd.DataFrame:
    """Create one row per municipality × quadrimester × broad team type."""
    grouped = c5.pivot_table(
        index=["municipality_ibge_code", "quadrimester", "team_type"],
        columns="classification",
        values="team_count",
        aggfunc="sum",
        observed=True,
    ).reset_index()

    for category in CLASSIFICATIONS:
        if category not in grouped:
            raise AnalysisError(f"Missing C5 class in normalized panel: {category}")
        grouped[category] = grouped[category].astype("int64")

    municipal_metadata = c5[
        ["municipality_ibge_code", "municipality_name", "uf", "region"]
    ].drop_duplicates()
    if municipal_metadata["municipality_ibge_code"].duplicated().any():
        raise AnalysisError("C5 municipal metadata are inconsistent within municipality codes.")
    grouped = grouped.merge(
        municipal_metadata,
        on="municipality_ibge_code",
        how="left",
        validate="many_to_one",
    )

    grouped["n_teams"] = grouped[list(CLASSIFICATIONS)].sum(axis=1)
    grouped["n_optimo"] = grouped[OUTCOME_CLASS]
    grouped["n_not_optimo"] = grouped["n_teams"] - grouped["n_optimo"]
    if (grouped["n_teams"] <= 0).any() or (grouped["n_not_optimo"] < 0).any():
        raise AnalysisError("Invalid grouped-binomial denominators.")
    grouped["proportion_optimo"] = grouped["n_optimo"] / grouped["n_teams"]

    covariate_columns = [
        "municipality_ibge_code",
        "population_resident_2022",
        "median_household_income_pc_2022_brl_nominal",
        "mean_household_income_pc_2022_brl_nominal",
        "income_median_z",
        "income_mean_z",
        "log_population_2022",
    ]
    frame = grouped.merge(
        cov[covariate_columns],
        on="municipality_ibge_code",
        how="left",
        validate="many_to_one",
        indicator=True,
    )
    frame["has_2022_covariates"] = frame["_merge"].eq("both")
    frame = frame.drop(columns="_merge")
    frame["quadrimester"] = pd.Categorical(
        frame["quadrimester"], categories=PERIODS, ordered=True
    )
    return frame.sort_values(
        ["team_type", "municipality_ibge_code", "quadrimester"]
    ).reset_index(drop=True)


def make_descriptive_tables(
    frame: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Summarize all periods without testing or implying temporal comparability."""
    distribution: list[dict[str, Any]] = []
    coverage: list[dict[str, Any]] = []

    for period in PERIODS:
        for team_type in TEAM_TYPES:
            subset = frame[
                (frame["quadrimester"].astype(str) == period)
                & (frame["team_type"] == team_type)
            ]
            if subset.empty:
                continue
            totals = subset[list(CLASSIFICATIONS)].sum()
            total_teams = int(totals.sum())
            row: dict[str, Any] = {
                "quadrimester": period,
                "team_type": team_type,
                "municipalities_with_c5": int(subset["municipality_ibge_code"].nunique()),
                "teams_classified": total_teams,
            }
            for category in CLASSIFICATIONS:
                row[f"teams_{category}"] = int(totals[category])
                row[f"proportion_{category}"] = (
                    float(totals[category] / total_teams) if total_teams else np.nan
                )
            distribution.append(row)

            coverage.append({
                "quadrimester": period,
                "team_type": team_type,
                "municipalities_with_c5": int(subset["municipality_ibge_code"].nunique()),
                "municipalities_with_2022_covariates": int(
                    subset.loc[subset["has_2022_covariates"], "municipality_ibge_code"].nunique()
                ),
                "municipalities_without_2022_covariates": int(
                    subset.loc[~subset["has_2022_covariates"], "municipality_ibge_code"].nunique()
                ),
                "states_with_c5": int(subset["uf"].nunique()),
                "teams_classified": total_teams,
                "municipality_team_type_observations": int(len(subset)),
            })

    return pd.DataFrame(distribution), pd.DataFrame(coverage)


def build_cross_section(
    frame: pd.DataFrame,
    period: str = PRIMARY_PERIOD,
) -> pd.DataFrame:
    """Select one official snapshot and exclude municipalities without 2022 covariates."""
    selected = frame[
        (frame["quadrimester"].astype(str) == period)
        & frame["has_2022_covariates"]
    ].copy()
    selected = selected.dropna(
        subset=["income_median_z", "income_mean_z", "log_population_2022", "region"]
    )
    if selected.duplicated(["municipality_ibge_code", "team_type"]).any():
        raise AnalysisError("Cross-sectional dataset has duplicate municipal/team-type rows.")
    return selected.reset_index(drop=True)


def build_cross_sectional_design(
    data: pd.DataFrame,
    income_column: str,
) -> pd.DataFrame:
    income = pd.to_numeric(data[income_column], errors="coerce")
    log_population = pd.to_numeric(data["log_population_2022"], errors="coerce")
    if income.isna().any() or log_population.isna().any():
        raise AnalysisError("Cross-sectional model covariates contain missing values.")

    region = pd.get_dummies(
        data["region"].astype("category"),
        prefix="region",
        drop_first=True,
        dtype=float,
    )
    exog = pd.concat(
        [
            pd.Series(1.0, index=data.index, name="intercept"),
            income.rename("income_z").astype(float),
            log_population.rename("log_population_2022").astype(float),
            region,
        ],
        axis=1,
    ).astype(float)

    values = exog.to_numpy(dtype=float)
    if not np.isfinite(values).all():
        raise AnalysisError("Cross-sectional design matrix contains non-finite values.")
    if np.linalg.matrix_rank(values) != values.shape[1]:
        raise AnalysisError("Cross-sectional design matrix is rank deficient.")
    return exog


def fit_fractional_logit_model(
    data: pd.DataFrame,
    income_column: str,
    model_name: str,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Fit a fractional-logit model with equal weight per municipality."""
    municipalities = int(data["municipality_ibge_code"].nunique())
    if municipalities < MIN_MUNICIPALITIES_FOR_MODEL:
        raise AnalysisError(
            f"{model_name}: only {municipalities} municipalities; "
            f"minimum is {MIN_MUNICIPALITIES_FOR_MODEL}."
        )
    if data["team_type"].nunique() != 1:
        raise AnalysisError("Each fractional-logit model must contain exactly one team type.")
    if set(data["quadrimester"].astype(str)) != {PRIMARY_PERIOD}:
        raise AnalysisError(f"Primary model must use {PRIMARY_PERIOD} only.")

    exog = build_cross_sectional_design(data, income_column)
    endog = pd.to_numeric(data["proportion_optimo"], errors="coerce").to_numpy(dtype=float)
    if not np.isfinite(endog).all() or (endog < 0).any() or (endog > 1).any():
        raise AnalysisError("Fractional-logit response must be finite and lie between 0 and 1.")

    import statsmodels.api as sm

    n_observations, n_parameters = exog.shape
    if n_observations <= n_parameters:
        raise AnalysisError(f"{model_name}: residual degrees of freedom are not positive.")
    small_sample_factor = n_observations / (n_observations - 1)

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = sm.GLM(
            endog,
            exog,
            family=sm.families.Binomial(),
        ).fit(
            cov_type="HC0",
            cov_kwds={"scaling_factor": small_sample_factor},
            maxiter=200,
            tol=1e-8,
        )

    warning_text = [str(item.message) for item in caught]
    if not bool(getattr(result, "converged", False)):
        raise AnalysisError(f"{model_name}: fractional-logit GLM did not converge.")
    params = np.asarray(result.params, dtype=float)
    standard_errors = np.asarray(result.bse, dtype=float)
    p_values = np.asarray(result.pvalues, dtype=float)
    intervals = np.asarray(result.conf_int(), dtype=float)
    if (
        not np.isfinite(params).all()
        or not np.isfinite(standard_errors).all()
        or not np.isfinite(p_values).all()
        or not np.isfinite(intervals).all()
        or (standard_errors <= 0).any()
    ):
        raise AnalysisError(f"{model_name}: model returned non-finite estimates or invalid standard errors.")

    coefficients = []
    for index, term in enumerate(exog.columns):
        beta = float(params[index])
        lower = float(intervals[index, 0])
        upper = float(intervals[index, 1])
        coefficients.append({
            "model": model_name,
            "model_type": "fractional-logit GLM",
            "period": PRIMARY_PERIOD,
            "team_type": str(data["team_type"].iloc[0]),
            "income_measure": income_column,
            "term": str(term),
            "beta_log_odds": beta,
            "robust_se_hc0_corrected": float(standard_errors[index]),
            "p_value": float(p_values[index]),
            "ci95_lower_beta": lower,
            "ci95_upper_beta": upper,
            "odds_ratio": float(np.exp(np.clip(beta, -50, 50))),
            "ci95_lower_or": float(np.exp(np.clip(lower, -50, 50))),
            "ci95_upper_or": float(np.exp(np.clip(upper, -50, 50))),
        })

    status = {
        "model": model_name,
        "model_type": "fractional-logit GLM",
        "period": PRIMARY_PERIOD,
        "team_type": str(data["team_type"].iloc[0]),
        "income_measure": income_column,
        "status": "estimated",
        "n_observations": int(len(data)),
        "n_municipalities": municipalities,
        "n_teams_described": int(data["n_teams"].sum()),
        "municipality_weighting": "equal weight per municipality",
        "covariance_type": "HC0 heteroskedasticity-robust",
        "covariance_small_sample_scaling_factor": float(small_sample_factor),
        "covariance_small_sample_correction": "n/(n-1), as documented for GLM HC0 in statsmodels 0.15.0",
        "deviance": float(result.deviance),
        "pearson_chi2": float(result.pearson_chi2),
        "df_resid": float(result.df_resid),
        "pearson_dispersion_diagnostic": (
            float(result.pearson_chi2 / result.df_resid)
            if float(result.df_resid) > 0 else None
        ),
        "warnings": warning_text,
        "statsmodels_version": __import__("statsmodels").__version__,
    }
    return pd.DataFrame(coefficients), status


def fit_grouped_binomial_model(
    data: pd.DataFrame,
    income_column: str,
    model_name: str,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Fit a grouped-binomial GLM for one quadrimester and one team type."""
    municipalities = int(data["municipality_ibge_code"].nunique())
    if municipalities < MIN_MUNICIPALITIES_FOR_MODEL:
        raise AnalysisError(
            f"{model_name}: only {municipalities} municipalities; "
            f"minimum is {MIN_MUNICIPALITIES_FOR_MODEL}."
        )
    if data["team_type"].nunique() != 1:
        raise AnalysisError("Each cross-sectional model must contain exactly one team type.")
    if set(data["quadrimester"].astype(str)) != {PRIMARY_PERIOD}:
        raise AnalysisError(f"Primary model must use {PRIMARY_PERIOD} only.")

    exog = build_cross_sectional_design(data, income_column)
    endog = np.column_stack([
        data["n_optimo"].astype(int).to_numpy(),
        data["n_not_optimo"].astype(int).to_numpy(),
    ])
    if (endog < 0).any() or (endog.sum(axis=1) <= 0).any():
        raise AnalysisError("Grouped-binomial successes/failures must be non-negative with positive totals.")

    import statsmodels.api as sm

    n_observations, n_parameters = exog.shape
    if n_observations <= n_parameters:
        raise AnalysisError(f"{model_name}: residual degrees of freedom are not positive.")
    small_sample_factor = n_observations / (n_observations - 1)

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = sm.GLM(
            endog,
            exog,
            family=sm.families.Binomial(),
        ).fit(
            cov_type="HC0",
            cov_kwds={"scaling_factor": small_sample_factor},
            maxiter=200,
            tol=1e-8,
        )

    warning_text = [str(item.message) for item in caught]
    if not bool(getattr(result, "converged", False)):
        raise AnalysisError(f"{model_name}: grouped-binomial GLM did not converge.")
    params = np.asarray(result.params, dtype=float)
    standard_errors = np.asarray(result.bse, dtype=float)
    p_values = np.asarray(result.pvalues, dtype=float)
    intervals = np.asarray(result.conf_int(), dtype=float)
    if (
        not np.isfinite(params).all()
        or not np.isfinite(standard_errors).all()
        or not np.isfinite(p_values).all()
        or not np.isfinite(intervals).all()
        or (standard_errors <= 0).any()
    ):
        raise AnalysisError(f"{model_name}: model returned non-finite estimates or invalid standard errors.")

    coefficients = []
    for index, term in enumerate(exog.columns):
        beta = float(params[index])
        lower = float(intervals[index, 0])
        upper = float(intervals[index, 1])
        coefficients.append({
            "model": model_name,
            "model_type": "grouped-binomial GLM",
            "period": PRIMARY_PERIOD,
            "team_type": str(data["team_type"].iloc[0]),
            "income_measure": income_column,
            "term": str(term),
            "beta_log_odds": beta,
            "robust_se_hc0_corrected": float(standard_errors[index]),
            "p_value": float(p_values[index]),
            "ci95_lower_beta": lower,
            "ci95_upper_beta": upper,
            "odds_ratio": float(np.exp(np.clip(beta, -50, 50))),
            "ci95_lower_or": float(np.exp(np.clip(lower, -50, 50))),
            "ci95_upper_or": float(np.exp(np.clip(upper, -50, 50))),
        })

    status = {
        "model": model_name,
        "model_type": "grouped-binomial GLM",
        "period": PRIMARY_PERIOD,
        "team_type": str(data["team_type"].iloc[0]),
        "income_measure": income_column,
        "status": "estimated",
        "n_observations": int(len(data)),
        "n_municipalities": municipalities,
        "n_teams": int(data["n_teams"].sum()),
        "municipality_weighting": "denominator-weighted by number of classified teams",
        "covariance_type": "HC0 heteroskedasticity-robust",
        "covariance_small_sample_scaling_factor": float(small_sample_factor),
        "covariance_small_sample_correction": "n/(n-1), as documented for GLM HC0 in statsmodels 0.15.0",
        "deviance": float(result.deviance),
        "pearson_chi2": float(result.pearson_chi2),
        "df_resid": float(result.df_resid),
        "pearson_dispersion": (
            float(result.pearson_chi2 / result.df_resid)
            if float(result.df_resid) > 0 else None
        ),
        "overdispersion_flag": (
            bool(float(result.pearson_chi2 / result.df_resid) > 1.5)
            if float(result.df_resid) > 0 else None
        ),
        "adjustment_variables": [
            "municipal median or mean household income per capita, standardized",
            "log population resident in 2022",
            "macrorregion fixed effects",
        ],
        "warnings": warning_text,
        "statsmodels_version": __import__("statsmodels").__version__,
    }
    return pd.DataFrame(coefficients), status



def fit_fractional_spline_model(
    data: pd.DataFrame,
    income_column: str,
    income_raw_column: str,
    model_name: str,
) -> tuple[pd.DataFrame, dict[str, Any], pd.DataFrame]:
    """Fit an equal-municipality fractional logit with a natural cubic income spline."""
    from patsy import build_design_matrices, dmatrix
    from scipy.special import expit
    import statsmodels.api as sm

    data = data.reset_index(drop=True).copy()
    municipalities = int(data["municipality_ibge_code"].nunique())
    if municipalities < MIN_MUNICIPALITIES_FOR_MODEL:
        raise AnalysisError(
            f"{model_name}: only {municipalities} municipalities; "
            f"minimum is {MIN_MUNICIPALITIES_FOR_MODEL}."
        )
    if data["team_type"].nunique() != 1:
        raise AnalysisError("Each spline model must contain exactly one team type.")
    if set(data["quadrimester"].astype(str)) != {PRIMARY_PERIOD}:
        raise AnalysisError(f"Spline model must use {PRIMARY_PERIOD} only.")

    base_design = build_cross_sectional_design(data, income_column).drop(columns=["income_z"])
    spline_design = dmatrix(
        "cr(x, df=4, constraints='center') - 1",
        {"x": pd.to_numeric(data[income_column], errors="coerce").to_numpy(dtype=float)},
        return_type="dataframe",
    )
    spline_columns = [f"income_spline_{index + 1}" for index in range(spline_design.shape[1])]
    spline_design.columns = spline_columns
    exog = pd.concat([base_design, spline_design], axis=1).astype(float)
    values = exog.to_numpy(dtype=float)
    if not np.isfinite(values).all() or np.linalg.matrix_rank(values) != values.shape[1]:
        raise AnalysisError(f"{model_name}: spline design matrix is non-finite or rank deficient.")

    endog = pd.to_numeric(data["proportion_optimo"], errors="coerce").to_numpy(dtype=float)
    if not np.isfinite(endog).all() or (endog < 0).any() or (endog > 1).any():
        raise AnalysisError("Fractional-logit response must be finite and lie between 0 and 1.")

    n_observations, n_parameters = exog.shape
    if n_observations <= n_parameters:
        raise AnalysisError(f"{model_name}: residual degrees of freedom are not positive.")
    small_sample_factor = n_observations / (n_observations - 1)

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = sm.GLM(
            endog,
            exog,
            family=sm.families.Binomial(),
        ).fit(
            cov_type="HC0",
            cov_kwds={"scaling_factor": small_sample_factor},
            maxiter=300,
            tol=1e-8,
        )
    warning_text = [str(item.message) for item in caught]
    if not bool(getattr(result, "converged", False)):
        raise AnalysisError(f"{model_name}: spline fractional-logit did not converge.")

    params = np.asarray(result.params, dtype=float)
    standard_errors = np.asarray(result.bse, dtype=float)
    p_values = np.asarray(result.pvalues, dtype=float)
    intervals = np.asarray(result.conf_int(), dtype=float)
    covariance = np.asarray(result.cov_params(), dtype=float)
    if (
        not np.isfinite(params).all()
        or not np.isfinite(standard_errors).all()
        or not np.isfinite(p_values).all()
        or not np.isfinite(intervals).all()
        or not np.isfinite(covariance).all()
        or (standard_errors <= 0).any()
    ):
        raise AnalysisError(f"{model_name}: spline model returned non-finite estimates.")

    restriction = np.zeros((len(spline_columns), len(exog.columns)), dtype=float)
    for index, column in enumerate(spline_columns):
        restriction[index, exog.columns.get_loc(column)] = 1.0
    global_income_test = result.wald_test(restriction, scalar=True)
    global_chi2 = float(np.asarray(global_income_test.statistic).squeeze())
    global_p = float(np.asarray(global_income_test.pvalue).squeeze())

    # A linear income effect is a one-dimensional subspace of the natural
    # cubic spline basis. Test the three orthogonal restrictions required for
    # the spline to reduce to a linear function on the observed income scale.
    from scipy.linalg import null_space

    income_z_values = pd.to_numeric(data[income_column], errors="coerce").to_numpy(dtype=float)
    # Patsy's centered natural-spline basis excludes the intercept, which is
    # already included in the model's base design. Remove the sample mean
    # before projecting the linear component into the spline basis.
    centered_income_z = income_z_values - float(np.mean(income_z_values))
    spline_basis = spline_design.to_numpy(dtype=float)
    linear_representation, *_ = np.linalg.lstsq(spline_basis, centered_income_z, rcond=None)
    linear_span_error = float(
        np.linalg.norm(spline_basis @ linear_representation - centered_income_z)
        / max(np.linalg.norm(centered_income_z), np.finfo(float).eps)
    )
    if linear_span_error > 1e-8:
        raise AnalysisError(
            f"{model_name}: linear income term is not represented by the natural spline basis "
            f"(relative projection error={linear_span_error:.3g})."
        )
    nonlinear_basis = null_space(linear_representation.reshape(1, -1)).T
    if nonlinear_basis.shape[0] != len(spline_columns) - 1:
        raise AnalysisError(f"{model_name}: failed to construct spline nonlinearity restrictions.")
    nonlinear_restriction = np.zeros((nonlinear_basis.shape[0], len(exog.columns)), dtype=float)
    for index, column in enumerate(spline_columns):
        nonlinear_restriction[:, exog.columns.get_loc(column)] = nonlinear_basis[:, index]
    nonlinearity_test = result.wald_test(nonlinear_restriction, scalar=True)
    nonlinearity_chi2 = float(np.asarray(nonlinearity_test.statistic).squeeze())
    nonlinearity_p = float(np.asarray(nonlinearity_test.pvalue).squeeze())

    coefficients: list[dict[str, Any]] = []
    for index, term in enumerate(exog.columns):
        if term in spline_columns:
            continue
        beta = float(params[index])
        lower = float(intervals[index, 0])
        upper = float(intervals[index, 1])
        coefficients.append({
            "model": model_name,
            "model_type": "fractional-logit GLM with natural cubic spline",
            "period": PRIMARY_PERIOD,
            "team_type": str(data["team_type"].iloc[0]),
            "income_measure": income_column,
            "term": str(term),
            "term_role": "adjustment_or_intercept",
            "beta_log_odds": beta,
            "robust_se_hc0_corrected": float(standard_errors[index]),
            "p_value": float(p_values[index]),
            "ci95_lower_beta": lower,
            "ci95_upper_beta": upper,
            "odds_ratio": float(np.exp(np.clip(beta, -50, 50))),
            "ci95_lower_or": float(np.exp(np.clip(lower, -50, 50))),
            "ci95_upper_or": float(np.exp(np.clip(upper, -50, 50))),
        })
    coefficients.append({
        "model": model_name,
        "model_type": "fractional-logit GLM with natural cubic spline",
        "period": PRIMARY_PERIOD,
        "team_type": str(data["team_type"].iloc[0]),
        "income_measure": income_column,
        "term": "income_spline_global_wald_test",
        "term_role": "joint_test_of_income_spline",
        "beta_log_odds": np.nan,
        "robust_se_hc0_corrected": np.nan,
        "p_value": global_p,
        "ci95_lower_beta": np.nan,
        "ci95_upper_beta": np.nan,
        "odds_ratio": np.nan,
        "ci95_lower_or": np.nan,
        "ci95_upper_or": np.nan,
        "wald_chi2": global_chi2,
        "wald_df": int(len(spline_columns)),
    })
    coefficients.append({
        "model": model_name,
        "model_type": "fractional-logit GLM with natural cubic spline",
        "period": PRIMARY_PERIOD,
        "team_type": str(data["team_type"].iloc[0]),
        "income_measure": income_column,
        "term": "income_spline_nonlinearity_wald_test",
        "term_role": "joint_test_of_deviation_from_linearity",
        "beta_log_odds": np.nan,
        "robust_se_hc0_corrected": np.nan,
        "p_value": nonlinearity_p,
        "ci95_lower_beta": np.nan,
        "ci95_upper_beta": np.nan,
        "odds_ratio": np.nan,
        "ci95_lower_or": np.nan,
        "ci95_upper_or": np.nan,
        "wald_chi2": nonlinearity_chi2,
        "wald_df": int(len(spline_columns) - 1),
        "relative_projection_error": linear_span_error,
    })

    # Marginally standardized predicted municipal proportions at selected
    # income percentiles, averaging over the observed region/population mix.
    # Dense grid for a continuous spline plot plus exact reporting percentiles.
    quantile_levels = tuple(sorted(set(np.linspace(0.05, 0.95, 101).tolist() + [0.25, 0.50, 0.75])))
    standardized_values = data[income_column].quantile(quantile_levels)
    raw_income_values = data[income_raw_column].quantile(quantile_levels)
    predictions: list[dict[str, Any]] = []
    design_info = spline_design.design_info
    for quantile, z_value, raw_value in zip(quantile_levels, standardized_values, raw_income_values):
        new_spline = build_design_matrices(
            [design_info],
            {"x": np.repeat(float(z_value), len(data))},
            return_type="dataframe",
        )[0]
        new_spline.columns = spline_columns
        new_design = pd.concat([base_design, new_spline.reset_index(drop=True)], axis=1)
        new_design = new_design[exog.columns].astype(float)
        new_values = new_design.to_numpy(dtype=float)
        linear_predictor = new_values @ params
        fitted = expit(linear_predictor)
        predicted_mean = float(np.mean(fitted))
        gradient = np.mean((fitted * (1.0 - fitted))[:, None] * new_values, axis=0)
        variance = float(gradient @ covariance @ gradient.T)
        se_mean = float(np.sqrt(max(0.0, variance)))
        predictions.append({
            "model": model_name,
            "period": PRIMARY_PERIOD,
            "team_type": str(data["team_type"].iloc[0]),
            "income_measure": income_raw_column,
            "income_percentile": float(quantile * 100),
            "income_z": float(z_value),
            "income_brl_nominal_2022": float(raw_value),
            "adjusted_mean_municipal_proportion_optimo": predicted_mean,
            "ci95_lower": max(0.0, predicted_mean - 1.96 * se_mean),
            "ci95_upper": min(1.0, predicted_mean + 1.96 * se_mean),
            "n_municipalities": municipalities,
            "weighting": "equal weight per municipality",
        })

    status = {
        "model": model_name,
        "model_type": "fractional-logit GLM with natural cubic spline",
        "period": PRIMARY_PERIOD,
        "team_type": str(data["team_type"].iloc[0]),
        "income_measure": income_column,
        "status": "estimated",
        "n_observations": int(len(data)),
        "n_municipalities": municipalities,
        "n_teams_described": int(data["n_teams"].sum()),
        "municipality_weighting": "equal weight per municipality",
        "income_spline_df": len(spline_columns),
        "income_spline_global_wald_chi2": global_chi2,
        "income_spline_global_wald_df": len(spline_columns),
        "income_spline_global_wald_p": global_p,
        "income_spline_nonlinearity_wald_chi2": nonlinearity_chi2,
        "income_spline_nonlinearity_wald_df": len(spline_columns) - 1,
        "income_spline_nonlinearity_wald_p": nonlinearity_p,
        "income_linear_projection_relative_error": linear_span_error,
        "covariance_type": "HC0 heteroskedasticity-robust",
        "covariance_small_sample_scaling_factor": float(small_sample_factor),
        "covariance_small_sample_correction": "n/(n-1), finite-sample correction applied to GLM HC0",
        "pearson_dispersion_diagnostic": (
            float(result.pearson_chi2 / result.df_resid)
            if float(result.df_resid) > 0 else None
        ),
        "warnings": warning_text,
        "statsmodels_version": __import__("statsmodels").__version__,
    }
    return pd.DataFrame(coefficients), status, pd.DataFrame(predictions)


def create_figures(
    distribution: pd.DataFrame,
    cross_section: pd.DataFrame,
    spline_predictions: pd.DataFrame | None = None,
) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    if distribution.empty or cross_section.empty:
        raise AnalysisError("Descriptive distribution or primary cross-section is empty.")

    # All historical periods are shown separately; this is not a trend test.
    labels = []
    figure, axis = plt.subplots(figsize=(11, 6))
    x = np.arange(len(distribution))
    bottom = np.zeros(len(distribution))
    for category in CLASSIFICATIONS:
        values = distribution[f"proportion_{category}"].to_numpy(dtype=float)
        axis.bar(x, values, bottom=bottom, label=category)
        bottom += values
    labels = [
        f"{row.quadrimester}\n{row.team_type}"
        for row in distribution.itertuples()
    ]
    axis.set_xticks(x, labels)
    axis.set_ylabel("Proporção de equipes classificadas")
    axis.set_ylim(0, 1)
    axis.set_title("Distribuição descritiva das classificações C5 por período e tipo")
    axis.legend(title="Classificação")
    axis.grid(True, axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(FIGURES_DIR / "c5-classification-distribution-descriptive.png", dpi=300)
    plt.close(figure)

    figure, axis = plt.subplots(figsize=(9, 6))
    for team_type in TEAM_TYPES:
        subset = cross_section[cross_section["team_type"] == team_type]
        axis.scatter(
            subset["median_household_income_pc_2022_brl_nominal"],
            subset["proportion_optimo"],
            alpha=0.22,
            s=12,
            label=f"{team_type}: municípios",
        )
        if spline_predictions is not None and not spline_predictions.empty:
            curve = spline_predictions[spline_predictions["team_type"] == team_type].sort_values(
                "income_brl_nominal_2022"
            )
            if not curve.empty:
                x_values = curve["income_brl_nominal_2022"].to_numpy(dtype=float)
                y_values = curve["adjusted_mean_municipal_proportion_optimo"].to_numpy(dtype=float)
                lower = curve["ci95_lower"].to_numpy(dtype=float)
                upper = curve["ci95_upper"].to_numpy(dtype=float)
                line = axis.plot(x_values, y_values, marker="o", linewidth=2.2, label=f"{team_type}: spline ajustada")
                axis.fill_between(x_values, lower, upper, alpha=0.16, color=line[0].get_color())
    axis.set_xlabel("Rendimento domiciliar per capita mediano (R$ nominais de 2022)")
    axis.set_ylabel("Proporção municipal ajustada de equipes classificadas como Ótimo")
    axis.set_ylim(0, 1)
    axis.set_title(f"Rendimento municipal e C5 Ótimo — {PRIMARY_PERIOD}")
    axis.legend(title="Tipo de equipe")
    axis.grid(True, alpha=0.25)
    figure.tight_layout()
    figure.savefig(FIGURES_DIR / "c5-income-association-2026Q2.png", dpi=300)
    plt.close(figure)


def run_analysis() -> dict[str, Any]:
    c5, cov, source_integrity = load_and_validate_inputs()
    frame = build_analysis_frame(c5, cov)
    distribution, coverage = make_descriptive_tables(frame)
    cross_section = build_cross_section(frame, PRIMARY_PERIOD)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    distribution.to_csv(
        RESULTS_DIR / "c5-distribution-by-period-and-team-type.csv",
        index=False,
    )
    coverage.to_csv(
        RESULTS_DIR / "c5-coverage-by-period-and-team-type.csv",
        index=False,
    )

    municipality_description = cov[
        cov["municipality_ibge_code"].isin(
            cross_section["municipality_ibge_code"].unique()
        )
    ].drop_duplicates("municipality_ibge_code")
    covariate_rows = []
    for label, series in (
        ("median_income_pc_2022_brl_nominal", municipality_description["median_household_income_pc_2022_brl_nominal"]),
        ("mean_income_pc_2022_brl_nominal", municipality_description["mean_household_income_pc_2022_brl_nominal"]),
        ("population_resident_2022", municipality_description["population_resident_2022"]),
    ):
        covariate_rows.append({
            "variable": label,
            "municipalities": int(series.notna().sum()),
            "mean": float(series.mean()),
            "sd": float(series.std(ddof=1)),
            "median": float(series.median()),
            "p25": float(series.quantile(0.25)),
            "p75": float(series.quantile(0.75)),
            "min": float(series.min()),
            "max": float(series.max()),
        })
    pd.DataFrame(covariate_rows).to_csv(
        RESULTS_DIR / "municipal-covariate-description-2026Q2.csv",
        index=False,
    )
    cross_section.to_csv(
        RESULTS_DIR / "c5-municipal-proportions-2026Q2.csv",
        index=False,
    )

    coefficient_frames = []
    model_statuses = []
    primary_failures = []
    spline_prediction_frames = []

    # Primary model: natural cubic spline fractional logit for eSF, equal
    # municipal weights. eAP spline is exploratory because the public type
    # aggregates cannot separate eAP subtype 70 from subtype 76.
    for team_type in TEAM_TYPES:
        subset = cross_section[cross_section["team_type"] == team_type].copy()
        model_name = f"{team_type}_median_spline_{PRIMARY_PERIOD}"
        is_primary = team_type == "eSF"
        model_role = "primary" if is_primary else "exploratory"
        try:
            coefficients, status, predictions = fit_fractional_spline_model(
                subset,
                "income_median_z",
                "median_household_income_pc_2022_brl_nominal",
                model_name,
            )
            status["primary_model"] = is_primary
            status["model_role"] = model_role
            coefficients["primary_model"] = is_primary
            coefficients["model_role"] = model_role
            predictions["model_role"] = model_role
            coefficient_frames.append(coefficients)
            spline_prediction_frames.append(predictions)
        except Exception as exc:
            status = {
                "model": model_name,
                "model_type": "fractional-logit GLM with natural cubic spline",
                "period": PRIMARY_PERIOD,
                "team_type": team_type,
                "income_measure": "income_median_z",
                "primary_model": is_primary,
                "model_role": model_role,
                "status": "not_estimated",
                "error": f"{type(exc).__name__}: {str(exc)[:1200]}",
                "n_observations": int(len(subset)),
                "n_municipalities": int(subset["municipality_ibge_code"].nunique()),
                "n_teams_described": int(subset["n_teams"].sum()) if not subset.empty else 0,
            }
            if is_primary:
                primary_failures.append(status)
        model_statuses.append(status)

    # Linear fractional-logit models are functional-form/exposure sensitivities.
    for team_type in TEAM_TYPES:
        subset = cross_section[cross_section["team_type"] == team_type].copy()
        for measure, income_column in (
            ("median", "income_median_z"),
            ("mean", "income_mean_z"),
        ):
            model_name = f"{team_type}_{measure}_linear_fractional_{PRIMARY_PERIOD}"
            model_role = (
                "linear_functional_form_sensitivity" if team_type == "eSF" and measure == "median"
                else "mean_exposure_sensitivity" if team_type == "eSF"
                else "exploratory_linear_sensitivity"
            )
            try:
                coefficients, status = fit_fractional_logit_model(
                    subset, income_column, model_name
                )
                status["primary_model"] = False
                status["model_role"] = model_role
                coefficients["primary_model"] = False
                coefficients["model_role"] = model_role
                coefficient_frames.append(coefficients)
            except Exception as exc:
                status = {
                    "model": model_name,
                    "model_type": "fractional-logit GLM",
                    "period": PRIMARY_PERIOD,
                    "team_type": team_type,
                    "income_measure": income_column,
                    "primary_model": False,
                    "model_role": model_role,
                    "status": "not_estimated",
                    "error": f"{type(exc).__name__}: {str(exc)[:1200]}",
                    "n_observations": int(len(subset)),
                    "n_municipalities": int(subset["municipality_ibge_code"].nunique()),
                    "n_teams_described": int(subset["n_teams"].sum()) if not subset.empty else 0,
                }
            model_statuses.append(status)

    # Secondary estimand sensitivity: grouped-binomial models weight a
    # municipality by its number of classified teams, targeting the average
    # team rather than the average municipality.
    weighted_subset = cross_section[cross_section["team_type"] == "eSF"].copy()
    for measure, income_column in (
        ("median", "income_median_z"),
        ("mean", "income_mean_z"),
    ):
        model_name = f"eSF_{measure}_team_weighted_{PRIMARY_PERIOD}"
        try:
            coefficients, status = fit_grouped_binomial_model(
                weighted_subset, income_column, model_name
            )
            status["primary_model"] = False
            status["model_role"] = "team_weighted_estimand_sensitivity"
            coefficients["primary_model"] = False
            coefficients["model_role"] = "team_weighted_estimand_sensitivity"
            coefficient_frames.append(coefficients)
        except Exception as exc:
            status = {
                "model": model_name,
                "model_type": "grouped-binomial GLM",
                "period": PRIMARY_PERIOD,
                "team_type": "eSF",
                "income_measure": income_column,
                "primary_model": False,
                "model_role": "team_weighted_estimand_sensitivity",
                "status": "not_estimated",
                "error": f"{type(exc).__name__}: {str(exc)[:1200]}",
                "n_observations": int(len(weighted_subset)),
                "n_municipalities": int(weighted_subset["municipality_ibge_code"].nunique()),
                "n_teams": int(weighted_subset["n_teams"].sum()) if not weighted_subset.empty else 0,
            }
        model_statuses.append(status)

    spline_predictions = (
        pd.concat(spline_prediction_frames, ignore_index=True)
        if spline_prediction_frames else pd.DataFrame()
    )
    if not spline_predictions.empty:
        spline_predictions.to_csv(
            RESULTS_DIR / "c5-income-spline-marginal-predictions-2026Q2.csv",
            index=False,
        )
        key_percentiles = spline_predictions[
            spline_predictions["income_percentile"].isin([5.0, 25.0, 50.0, 75.0, 95.0])
        ].copy()
        if len(key_percentiles) != 5 * key_percentiles["team_type"].nunique():
            raise AnalysisError("Could not extract all five prespecified income percentiles.")
        key_percentiles.to_csv(
            RESULTS_DIR / "c5-income-spline-key-percentiles-2026Q2.csv",
            index=False,
        )

    analysis_status = (
        "descriptive_only_primary_models_not_estimated"
        if primary_failures else "completed_cross_sectional"
    )
    coefficient_file = RESULTS_DIR / "cross-sectional-model-coefficients-2026Q2.csv"
    if coefficient_frames and not primary_failures:
        pd.concat(coefficient_frames, ignore_index=True).to_csv(
            coefficient_file,
            index=False,
        )
    elif coefficient_file.exists():
        coefficient_file.unlink()

    create_figures(distribution, cross_section, spline_predictions)
    manifest = {
        "analysis_status": analysis_status,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_integrity": source_integrity,
        "primary_analysis_period": PRIMARY_PERIOD,
        "descriptive_periods": list(PERIODS),
        "longitudinal_inference_performed": False,
        "temporal_comparability_status": "not_established; periods are descriptive only",
        "methodology_version_caveat": (
            "The current C5 note was signed in June 2026 and expanded eligible professional "
            "groups for BP/anthropometry while removing CBO 5151-05 from BP scoring. "
            "The 2026Q2 reference period spans May-August 2026, so no pre/post trend or "
            "time interaction is interpreted. Primary models describe the currently "
            "published 2026Q2 aggregate output only."
        ),
        "data": {
            "c5_file": C5_FILE.name,
            "c5_sha256": sha256_file(C5_FILE),
            "c5_manifest_sha256": sha256_file(C5_MANIFEST) if C5_MANIFEST.is_file() else None,
            "ibge_covariates_file": COVARIATES_FILE.name,
            "ibge_covariates_sha256": sha256_file(COVARIATES_FILE),
        },
        "primary_model": "equal-municipality fractional-logit GLM with 4-df natural cubic spline for median income in eSF",
        "functional_form_diagnostic": "linear fractional-logit models are reported as sensitivities; natural cubic spline is primary to avoid imposing a linear logit-income relationship",
        "primary_model_failures": primary_failures,
        "model_statuses": model_statuses,
        "spline_prediction_file": "c5-income-spline-marginal-predictions-2026Q2.csv" if not spline_predictions.empty else None,
        "spline_key_percentiles_file": "c5-income-spline-key-percentiles-2026Q2.csv" if not spline_predictions.empty else None,
        "post_2022_municipalities_without_2022_covariates": POST_CENSUS_MUNICIPALITIES,
        "model_exclusion_rule": (
            "All available C5 periods are described separately. Cross-sectional 2026Q2 "
            "models use complete municipal cases with 2022 income and population. "
            "Boa Esperança do Norte remains in C5 descriptive summaries but is not assigned "
            "2022 covariates and is excluded from covariate-adjusted models."
        ),
        "interpretation_boundary": (
            "The primary fractional-logit model estimates the association with the municipal proportion "
            "of teams classified as C5 Ótimo in the published 2026Q2 snapshot, weighting "
            "municipalities equally. Grouped-binomial sensitivity models weight municipalities "
            "by team counts. Neither estimates individual blood-pressure control or causal effects."
        ),
    }
    (RESULTS_DIR / "analysis-run-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return manifest


def main() -> int:
    try:
        result = run_analysis()
    except Exception as exc:
        print(f"ANALYSIS ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({
        "status": result["analysis_status"],
        "primary_period": result["primary_analysis_period"],
        "longitudinal_inference_performed": False,
        "models": [
            {
                "model": item["model"],
                "status": item["status"],
            }
            for item in result["model_statuses"]
        ],
        "manifest": "results/analysis-run-manifest.json",
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
