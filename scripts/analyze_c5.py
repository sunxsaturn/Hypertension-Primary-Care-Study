#!/usr/bin/env python3
"""Reproducible descriptive and GEE analysis of public aggregate SIAPS C5 data.

No patient-level data are used. The model outcome is the team-level C5
classification distribution, not individual blood-pressure control.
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
INCOME_MANIFEST = ROOT / "data/metadata/ibge_municipal_household_income_2022.json"
POPULATION_MANIFEST = ROOT / "data/metadata/ibge_municipal_population_2022.json"
RESULTS_DIR = ROOT / "results"
FIGURES_DIR = ROOT / "figures"

PERIODS = ("2025Q1", "2025Q2", "2025Q3", "2026Q1", "2026Q2")
TEAM_TYPES = ("eSF", "eAP")
CLASSIFICATIONS = ("Regular", "Suficiente", "Bom", "Ótimo")
OUTCOME_CLASS = "Ótimo"
MIN_CLUSTERS_FOR_GEE = 30

# Officially verified municipalities created after the 2022 Census.
# They remain in C5 descriptive results but are excluded from income models
# because no municipality-level 2022 covariates exist for them.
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
    """Raised when the real C5 dataset is not fit for the pre-specified analysis."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_frames(c5: pd.DataFrame, cov: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Validate C5 aggregate rows and municipality-level IBGE covariates."""
    c5 = c5.copy()
    cov = cov.copy()
    missing_c5 = C5_REQUIRED - set(c5.columns)
    if missing_c5:
        raise AnalysisError(f"C5 dataset is missing columns: {sorted(missing_c5)}")
    missing_cov = COVARIATE_REQUIRED - set(cov.columns)
    if missing_cov:
        raise AnalysisError(f"IBGE covariate table is missing columns: {sorted(missing_cov)}")

    c5["municipality_ibge_code"] = c5["municipality_ibge_code"].astype("string").str.strip()
    cov["municipality_ibge_code"] = cov["municipality_ibge_code"].astype("string").str.strip()
    if c5["municipality_ibge_code"].isna().any() or not c5["municipality_ibge_code"].str.fullmatch(r"\d{7}").all():
        raise AnalysisError("C5 contains invalid seven-digit municipal IBGE codes.")
    if cov["municipality_ibge_code"].isna().any() or not cov["municipality_ibge_code"].str.fullmatch(r"\d{7}").all():
        raise AnalysisError("IBGE covariates contain invalid seven-digit municipal codes.")
    if cov["municipality_ibge_code"].duplicated().any():
        raise AnalysisError("IBGE covariate table contains duplicate municipal codes.")

    c5["team_count"] = pd.to_numeric(c5["team_count"], errors="coerce")
    if c5["team_count"].isna().any() or (c5["team_count"] < 0).any() or (c5["team_count"] % 1 != 0).any():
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
    cov_metadata = cov[
        ["municipality_ibge_code", "municipality_name", "uf", "region"]
    ]
    checked_metadata = metadata.merge(
        cov_metadata,
        on="municipality_ibge_code",
        how="left",
        validate="one_to_one",
        suffixes=("_c5", "_ibge"),
        indicator=True,
    )
    missing_covariate_rows = checked_metadata[checked_metadata["_merge"] == "left_only"]
    for row in missing_covariate_rows.to_dict("records"):
        code = str(row["municipality_ibge_code"])
        expected = POST_CENSUS_MUNICIPALITIES.get(code)
        if expected is None:
            raise AnalysisError(
                f"C5 municipal code {code} has no 2022 covariates and is not a "
                "verified post-2022 municipality."
            )
        for column in ("municipality_name", "uf", "region"):
            observed = row.get(f"{column}_c5")
            if observed != expected[column]:
                raise AnalysisError(
                    f"Post-2022 municipality {code} has unexpected {column}: {observed!r}"
                )
    matched_metadata = checked_metadata[checked_metadata["_merge"] == "both"]
    for column in ("municipality_name", "uf", "region"):
        if (matched_metadata[f"{column}_c5"] != matched_metadata[f"{column}_ibge"]).any():
            raise AnalysisError(
                f"C5 and IBGE {column} values disagree for one or more municipalities."
            )

    key_columns = [
        "municipality_ibge_code", "quadrimester", "team_type", "classification"
    ]
    if c5.duplicated(key_columns).any():
        raise AnalysisError("Duplicate C5 aggregate keys detected.")

    groups = c5.groupby(
        ["municipality_ibge_code", "quadrimester", "team_type"], observed=True
    )["classification"].agg(lambda values: set(values))
    incomplete = groups[groups.map(lambda value: value != set(CLASSIFICATIONS))]
    if not incomplete.empty:
        raise AnalysisError(
            "At least one municipal-period-team-type group does not contain all four "
            f"mutually exclusive C5 classes: {incomplete.index[:10].tolist()}"
        )

    totals = c5.groupby(
        ["municipality_ibge_code", "quadrimester", "team_type"], observed=True
    )["team_count"].sum()
    if (totals <= 0).any():
        raise AnalysisError("C5 includes a municipal-period-team-type group with no classified teams.")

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

    for col, source_col in (
        ("income_median_z", "median_household_income_pc_2022_brl_nominal"),
        ("income_mean_z", "mean_household_income_pc_2022_brl_nominal"),
    ):
        sd = cov[source_col].std(ddof=0)
        if not np.isfinite(sd) or sd <= 0:
            raise AnalysisError(f"IBGE covariate {source_col} has no between-municipality variation.")
        cov[col] = (cov[source_col] - cov[source_col].mean()) / sd

    cov["log_population_2022"] = np.log(cov["population_resident_2022"])
    return c5, cov


def load_and_validate_inputs(
    c5_path: Path = C5_FILE,
    covariates_path: Path = COVARIATES_FILE,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load only normalized public aggregates and municipal IBGE covariates."""
    if not c5_path.is_file():
        raise FileNotFoundError(
            f"Validated SIAPS C5 dataset is missing: {c5_path}. "
            "Do not run analysis before the collector creates it."
        )
    if not covariates_path.is_file():
        raise FileNotFoundError(f"IBGE covariate table is missing: {covariates_path}")
    c5 = pd.read_csv(c5_path, dtype={"municipality_ibge_code": "string"})
    cov = pd.read_csv(covariates_path, dtype={"municipality_ibge_code": "string"})
    return validate_frames(c5, cov)


def build_analysis_frame(c5: pd.DataFrame, cov: pd.DataFrame) -> pd.DataFrame:
    """Build one row per municipality × period × broad team type.

    Post-2022 municipalities stay in the descriptive panel with missing 2022
    income/population covariates; they are not assigned neighbouring values.
    """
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
        raise AnalysisError("Invalid grouped-binomial success/failure denominators.")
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
    frame = frame.sort_values(
        ["team_type", "municipality_ibge_code", "quadrimester"]
    ).reset_index(drop=True)
    return frame


def make_descriptive_tables(
    frame: pd.DataFrame,
    cov: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Create team-distribution, coverage, and municipal covariate tables."""
    distribution = []
    coverage = []
    for period in PERIODS:
        for team_type in TEAM_TYPES:
            subset = frame[
                (frame["quadrimester"] == period) & (frame["team_type"] == team_type)
            ]
            if subset.empty:
                continue
            totals = subset[list(CLASSIFICATIONS)].sum()
            n_teams = int(totals.sum())
            n_municipalities = int(subset["municipality_ibge_code"].nunique())
            row = {
                "quadrimester": period,
                "team_type": team_type,
                "municipalities_with_c5": n_municipalities,
                "teams_classified": n_teams,
            }
            for category in CLASSIFICATIONS:
                row[f"teams_{category}"] = int(totals[category])
                row[f"proportion_{category}"] = float(totals[category] / n_teams) if n_teams else np.nan
            distribution.append(row)
            coverage.append({
                "quadrimester": period,
                "team_type": team_type,
                "municipalities_with_c5": n_municipalities,
                "municipalities_without_c5_in_ibge_frame": int(
                    len(cov) + len(POST_CENSUS_MUNICIPALITIES) - n_municipalities
                ),
                "municipalities_with_c5_without_2022_covariates": int(
                    subset.loc[~subset["has_2022_covariates"], "municipality_ibge_code"].nunique()
                ),
                "states_with_c5": int(subset["uf"].nunique()),
                "teams_classified": n_teams,
                "observations": int(len(subset)),
            })

    covariate_rows = []
    observed_codes = sorted(frame["municipality_ibge_code"].unique())
    observed = cov[cov["municipality_ibge_code"].isin(observed_codes)].drop_duplicates(
        "municipality_ibge_code"
    )
    for label, series in (
        ("median_income_pc_2022_brl_nominal", observed["median_household_income_pc_2022_brl_nominal"]),
        ("mean_income_pc_2022_brl_nominal", observed["mean_household_income_pc_2022_brl_nominal"]),
        ("population_resident_2022", observed["population_resident_2022"]),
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
    return (
        pd.DataFrame(distribution),
        pd.DataFrame(coverage),
        pd.DataFrame(covariate_rows),
    )


def build_design_matrix(data: pd.DataFrame, income_column: str) -> tuple[pd.DataFrame, list[str]]:
    """Construct an explicit categorical-time × income GEE design matrix."""
    income = data[income_column].astype(float).rename("income_z")
    period = pd.get_dummies(
        data["quadrimester"].astype(str), prefix="period", dtype=float
    )
    baseline = f"period_{PERIODS[0]}"
    if baseline in period:
        period = period.drop(columns=[baseline])
    if period.empty:
        raise AnalysisError("At least two quadrimesters are required to fit a time interaction.")

    interaction = period.mul(income, axis=0)
    interaction.columns = [f"income_x_{column}" for column in interaction.columns]
    region = pd.get_dummies(data["region"], prefix="region", drop_first=True, dtype=float)
    exog = pd.concat(
        [
            pd.Series(1.0, index=data.index, name="intercept"),
            income,
            period,
            interaction,
            region,
            data["log_population_2022"].astype(float).rename("log_population_2022"),
        ],
        axis=1,
    )
    exog = exog.astype(float)
    if not np.isfinite(exog.to_numpy()).all():
        raise AnalysisError("GEE design matrix contains non-finite values.")
    if np.linalg.matrix_rank(exog.to_numpy()) != exog.shape[1]:
        raise AnalysisError("GEE design matrix is rank deficient; model terms are not identifiable.")
    interaction_terms = list(interaction.columns)
    return exog, interaction_terms


def fit_gee_model(
    data: pd.DataFrame,
    income_column: str,
    model_name: str,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Fit grouped-binomial GEE with municipality as the repeated-measures cluster."""
    clusters = int(data["municipality_ibge_code"].nunique())
    if clusters < MIN_CLUSTERS_FOR_GEE:
        raise AnalysisError(
            f"{model_name}: only {clusters} municipal clusters; "
            f"minimum prespecified for robust GEE is {MIN_CLUSTERS_FOR_GEE}."
        )
    exog, interaction_terms = build_design_matrix(data, income_column)
    endog = np.column_stack(
        [
            data["n_optimo"].astype(int).to_numpy(),
            data["n_not_optimo"].astype(int).to_numpy(),
        ]
    )
    if endog.shape[1] != 2 or (endog < 0).any():
        raise AnalysisError(f"{model_name}: invalid grouped-binomial endog.")

    import statsmodels.api as sm

    model = sm.GEE(
        endog=endog,
        exog=exog,
        groups=data["municipality_ibge_code"].astype(str).to_numpy(),
        family=sm.families.Binomial(),
        cov_struct=sm.cov_struct.Exchangeable(),
    )
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = model.fit(maxiter=100, ctol=1e-6)

    warnings_text = [str(item.message) for item in caught]
    convergence_warnings = [
        message for message in warnings_text
        if "converg" in message.casefold() or "iteration limit" in message.casefold()
    ]
    if convergence_warnings:
        raise AnalysisError(
            f"{model_name}: GEE emitted a convergence warning: {convergence_warnings}"
        )

    params = np.asarray(result.params, dtype=float)
    standard_errors = np.asarray(result.bse, dtype=float)
    if not np.isfinite(params).all() or not np.isfinite(standard_errors).all():
        raise AnalysisError(f"{model_name}: GEE returned non-finite coefficients or standard errors.")
    if (standard_errors <= 0).any():
        raise AnalysisError(f"{model_name}: GEE returned non-positive standard errors.")

    ci = np.asarray(result.conf_int(), dtype=float)
    coefficient_rows = []
    for index, term in enumerate(exog.columns):
        beta = float(params[index])
        lower = float(ci[index, 0])
        upper = float(ci[index, 1])
        coefficient_rows.append({
            "model": model_name,
            "income_measure": income_column,
            "team_type": str(data["team_type"].iloc[0]),
            "term": term,
            "beta_log_odds": beta,
            "robust_se": float(standard_errors[index]),
            "p_value": float(np.asarray(result.pvalues, dtype=float)[index]),
            "ci95_lower_beta": lower,
            "ci95_upper_beta": upper,
            "odds_ratio": float(np.exp(beta)),
            "ci95_lower_or": float(np.exp(lower)),
            "ci95_upper_or": float(np.exp(upper)),
        })

    interaction_warning = None
    if interaction_terms:
        term_positions = [list(exog.columns).index(term) for term in interaction_terms]
        beta = params[term_positions]
        covariance = np.asarray(result.cov_params(), dtype=float)[np.ix_(term_positions, term_positions)]
        statistic = float(beta.T @ np.linalg.pinv(covariance) @ beta)
        from scipy.stats import chi2
        interaction_warning = {
            "chi_square": statistic,
            "degrees_of_freedom": int(len(term_positions)),
            "p_value": float(chi2.sf(statistic, len(term_positions))),
        }

    status = {
        "model": model_name,
        "team_type": str(data["team_type"].iloc[0]),
        "income_measure": income_column,
        "status": "estimated",
        "n_observations": int(len(data)),
        "n_municipal_clusters": clusters,
        "n_teams": int(data["n_teams"].sum()),
        "n_quadrimesters": int(data["quadrimester"].nunique()),
        "covariance_structure": "exchangeable",
        "covariance_type": "robust sandwich",
        "interaction_joint_test": interaction_warning,
        "warnings": warnings_text,
        "statsmodels_version": __import__("statsmodels").__version__,
    }
    return pd.DataFrame(coefficient_rows), status


def create_figures(distribution: pd.DataFrame) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    if distribution.empty:
        raise AnalysisError("No descriptive C5 distribution is available for figures.")

    figure, axis = plt.subplots(figsize=(9, 5.5))
    for team_type in TEAM_TYPES:
        subset = distribution[distribution["team_type"] == team_type].sort_values(
            "quadrimester"
        )
        if subset.empty:
            continue
        axis.plot(
            subset["quadrimester"].astype(str),
            subset["proportion_Ótimo"],
            marker="o",
            linewidth=2,
            label=team_type,
        )
    axis.set_ylabel("Proportion of teams classified as Ótimo")
    axis.set_xlabel("SIAPS quadrimester")
    axis.set_ylim(0, 1)
    axis.set_title("C5 team classification by quadrimester and broad team type")
    axis.legend(title="Team type")
    axis.grid(True, axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(FIGURES_DIR / "c5-optimo-by-period.png", dpi=300)
    plt.close(figure)

    class_columns = [f"proportion_{category}" for category in CLASSIFICATIONS]
    figure, axis = plt.subplots(figsize=(10, 6))
    categories = [f"{category}" for category in CLASSIFICATIONS]
    for team_type in TEAM_TYPES:
        subset = distribution[distribution["team_type"] == team_type].sort_values(
            "quadrimester"
        )
        if subset.empty:
            continue
        base = np.zeros(len(subset))
        for category, column in zip(categories, class_columns):
            values = subset[column].to_numpy(dtype=float)
            axis.bar(
                [f"{period}\n{team_type}" for period in subset["quadrimester"].astype(str)],
                values,
                bottom=base,
                label=category if team_type == TEAM_TYPES[0] else None,
            )
            base += values
    axis.set_ylabel("Proportion of all C5-classified teams")
    axis.set_ylim(0, 1)
    axis.set_title("Distribution of C5 team classifications")
    axis.legend(title="C5 classification")
    axis.grid(True, axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(FIGURES_DIR / "c5-classification-distribution.png", dpi=300)
    plt.close(figure)


def run_analysis() -> dict[str, Any]:
    c5, cov = load_and_validate_inputs()
    frame = build_analysis_frame(c5, cov)
    distribution, coverage, covariate_table = make_descriptive_tables(frame, cov)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    distribution.to_csv(RESULTS_DIR / "c5-distribution-by-period-and-team-type.csv", index=False)
    coverage.to_csv(RESULTS_DIR / "c5-coverage-by-period-and-team-type.csv", index=False)
    covariate_table.to_csv(RESULTS_DIR / "municipal-covariate-description.csv", index=False)

    expected_periods = set(PERIODS)
    observed_periods = set(frame["quadrimester"].dropna().astype(str))
    if observed_periods != expected_periods:
        raise AnalysisError(
            f"Expected all five pre-specified quadrimesters {sorted(expected_periods)}, "
            f"but found {sorted(observed_periods)}. Descriptive tables were written; "
            "no inferential model was fitted."
        )
    for team_type in TEAM_TYPES:
        type_periods = set(
            frame.loc[frame["team_type"] == team_type, "quadrimester"].dropna().astype(str)
        )
        if type_periods != expected_periods:
            raise AnalysisError(
                f"{team_type} does not contain all five quadrimesters: {sorted(type_periods)}. "
                "No inferential model was fitted for an incomplete type-specific panel."
            )

    create_figures(distribution)

    coefficient_frames = []
    model_statuses = []
    primary_failures = []
    for team_type in TEAM_TYPES:
        subset = frame[frame["team_type"] == team_type].copy()
        if subset.empty:
            raise AnalysisError(f"No C5 observations available for team type {team_type}.")
        for measure, income_column in (
            ("median", "income_median_z"),
            ("mean_sensitivity", "income_mean_z"),
        ):
            primary = team_type == "eSF" and measure == "median"
            model_role = (
                "primary" if primary
                else "sensitivity" if team_type == "eSF"
                else "exploratory"
            )
            model_name = f"{team_type}_{measure}"
            model_subset = subset.dropna(
                subset=[income_column, "log_population_2022", "region"]
            ).copy()
            excluded_codes = sorted(
                set(subset["municipality_ibge_code"])
                - set(model_subset["municipality_ibge_code"])
            )
            try:
                observed_model_periods = set(
                    model_subset["quadrimester"].dropna().astype(str)
                )
                if observed_model_periods != set(PERIODS):
                    raise AnalysisError(
                        f"Complete-case model panel lacks periods: "
                        f"{sorted(set(PERIODS) - observed_model_periods)}"
                    )
                coefficients, status = fit_gee_model(
                    model_subset, income_column, model_name
                )
                status["primary_model"] = primary
                status["model_role"] = model_role
                coefficients["model_role"] = model_role
                status["n_excluded_without_2022_covariates"] = int(len(excluded_codes))
                status["excluded_municipality_codes"] = excluded_codes
                coefficient_frames.append(coefficients)
            except Exception as exc:
                status = {
                    "model": model_name,
                    "team_type": team_type,
                    "income_measure": income_column,
                    "primary_model": primary,
                    "model_role": model_role,
                    "status": "not_estimated",
                    "error": f"{type(exc).__name__}: {str(exc)[:1000]}",
                    "n_observations": int(len(model_subset)),
                    "n_municipal_clusters": int(model_subset["municipality_ibge_code"].nunique()),
                    "n_excluded_without_2022_covariates": int(len(excluded_codes)),
                    "excluded_municipality_codes": excluded_codes,
                }
                if primary:
                    primary_failures.append(status)
            model_statuses.append(status)

    analysis_status = (
        "descriptive_only_primary_models_not_estimated"
        if primary_failures else "completed"
    )
    if coefficient_frames and not primary_failures:
        pd.concat(coefficient_frames, ignore_index=True).to_csv(
            RESULTS_DIR / "gee-model-coefficients.csv", index=False
        )
    elif (RESULTS_DIR / "gee-model-coefficients.csv").exists():
        (RESULTS_DIR / "gee-model-coefficients.csv").unlink()

    model_doc = {
        "analysis_status": analysis_status,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "data": {
            "c5_file": C5_FILE.name,
            "c5_sha256": sha256_file(C5_FILE),
            "c5_manifest_sha256": sha256_file(C5_MANIFEST) if C5_MANIFEST.is_file() else None,
            "ibge_covariates_file": COVARIATES_FILE.name,
            "ibge_covariates_sha256": sha256_file(COVARIATES_FILE),
        },
        "primary_model_failures": primary_failures,
        "model_statuses": model_statuses,
        "post_2022_municipalities_without_2022_covariates": POST_CENSUS_MUNICIPALITIES,
        "model_exclusion_rule": (
            "C5 descriptive summaries include all municipalities with valid C5 counts; "
            "income-associated GEE models use complete cases with 2022 income and population. "
            "Post-2022 municipalities are not assigned 2022 covariates from other territories."
        ),
        "primary_inferential_model": (
            "eSF only: the public eAP category does not separate types 70 and 76, while C5 has "
            "a specific scoring rule for eAP type 76. The pooled eAP analysis is exploratory."
        ),
        "interpretation_boundary": (
            "Models estimate ecological associations with the municipal proportion of teams "
            "classified as C5 Ótimo; they do not estimate individual blood-pressure control "
            "or causal effects. Quadrimester contrasts use data retrieved together in December "
            "2026 and are subject to historical SIAPS reprocessing and methodology/version effects."
        ),
    }
    (RESULTS_DIR / "analysis-run-manifest.json").write_text(
        json.dumps(model_doc, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return model_doc


def main() -> int:
    try:
        result = run_analysis()
    except Exception as exc:
        print(f"ANALYSIS ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({
        "status": result["analysis_status"],
        "models": [
            {"model": item["model"], "status": item["status"]}
            for item in result["model_statuses"]
        ],
        "manifest": "results/analysis-run-manifest.json",
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
