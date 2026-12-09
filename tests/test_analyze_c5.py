from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "analyze_c5.py"
SPEC = importlib.util.spec_from_file_location("analyze_c5", SCRIPT)
assert SPEC and SPEC.loader
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class C5AnalysisTests(unittest.TestCase):
    def setUp(self) -> None:
        rng = np.random.default_rng(20261209)
        self.c5_rows = []
        self.covariate_rows = []
        self.municipalities = 60

        for index in range(self.municipalities):
            code = f"110{index:02d}00"
            name = f"Municipio {index:03d} - RO"
            median_income = float(700 + index * 17 + rng.normal(0, 35))
            mean_income = median_income * float(1.7 + rng.normal(0, 0.04))
            population = int(8000 + index * 1150 + rng.integers(0, 2500))
            region = ("Norte", "Nordeste", "Sudeste", "Sul", "Centro-Oeste")[index % 5]
            uf = ("RO", "MA", "MG", "PR", "GO")[index % 5]

            self.covariate_rows.append({
                "municipality_ibge_code": code,
                "municipality_name": name,
                "uf": uf,
                "region": region,
                "population_resident_2022": population,
                "median_household_income_pc_2022_brl_nominal": median_income,
                "mean_household_income_pc_2022_brl_nominal": mean_income,
            })

            for period_index, period in enumerate(module.PERIODS):
                for team_type in module.TEAM_TYPES:
                    probability = 0.24 + 0.0015 * index + 0.012 * period_index
                    if team_type == "eAP":
                        probability -= 0.04
                    total = int(70 + rng.integers(0, 40))
                    optimal = int(rng.binomial(total, min(max(probability, 0.08), 0.75)))
                    remaining = total - optimal
                    good = int(round(remaining * 0.58))
                    sufficient = int(round(remaining * 0.27))
                    regular = remaining - good - sufficient
                    for category, count in (
                        ("Ótimo", optimal),
                        ("Bom", good),
                        ("Suficiente", sufficient),
                        ("Regular", regular),
                    ):
                        self.c5_rows.append({
                            "municipality_ibge_code": code,
                            "municipality_name": name,
                            "uf": uf,
                            "region": region,
                            "quadrimester": period,
                            "team_type": team_type,
                            "classification": category,
                            "team_count": count,
                        })

    def frames(self):
        return pd.DataFrame(self.c5_rows), pd.DataFrame(self.covariate_rows)

    def test_source_integrity_verifies_raw_and_processed_hashes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            metadata = root / "data" / "metadata"
            processed = root / "data" / "processed"
            raw = root / "data" / "raw"
            metadata.mkdir(parents=True)
            processed.mkdir(parents=True)
            raw.mkdir(parents=True)

            def write(path: Path, payload: bytes) -> str:
                path.write_bytes(payload)
                return hashlib.sha256(payload).hexdigest()

            c5_processed = b"municipality,period\\n"
            cov_processed = b"municipality,income\\n"
            income_processed = b"municipality,income\\n"
            population_processed = b"municipality,population\\n"
            c5_hash = write(processed / "c5_municipio_quadrimestre.csv", c5_processed)
            cov_hash = write(processed / "ibge_municipal_covariates_2022.csv", cov_processed)
            income_hash = write(processed / "ibge_municipal_household_income_2022.csv", income_processed)
            population_hash = write(processed / "ibge_municipal_population_2022.csv", population_processed)

            income_raw_name = "income-source.json"
            population_raw_name = "population-source.json"
            income_raw_hash = write(raw / income_raw_name, b"income source")
            population_raw_hash = write(raw / population_raw_name, b"population source")

            raw_files = []
            for period in module.PERIODS:
                for index in range(27):
                    filename = f"siaps_{period}_{index:02d}.json.gz"
                    payload = f"{period}-{index}".encode()
                    digest = write(raw / filename, payload)
                    raw_files.append({
                        "filename": filename,
                        "sha256": digest,
                        "bytes": len(payload),
                    })

            periods = [
                {
                    "quadrimester": period,
                    "states_requested": 27,
                    "states_responded": 27,
                }
                for period in module.PERIODS
            ]
            (metadata / "siaps_c5_manifest.json").write_text(json.dumps({
                "processed_file": "c5_municipio_quadrimestre.csv",
                "processed_sha256": c5_hash,
                "processed_rows": 1,
                "person_level_data": False,
                "team_identifiers_included": False,
                "periods": periods,
                "raw_files": raw_files,
            }), encoding="utf-8")

            (metadata / "ibge_municipal_covariates_2022.json").write_text(json.dumps({
                "output_file": "ibge_municipal_covariates_2022.csv",
                "output_sha256": cov_hash,
                "municipal_rows": 1,
            }), encoding="utf-8")
            (metadata / "ibge_municipal_household_income_2022.json").write_text(json.dumps({
                "processed_csv_file": "ibge_municipal_household_income_2022.csv",
                "processed_csv_sha256": income_hash,
                "raw_json_file": income_raw_name,
                "raw_json_sha256": income_raw_hash,
            }), encoding="utf-8")
            (metadata / "ibge_municipal_population_2022.json").write_text(json.dumps({
                "processed_csv_file": "ibge_municipal_population_2022.csv",
                "processed_csv_sha256": population_hash,
                "raw_json_file": population_raw_name,
                "raw_json_sha256": population_raw_hash,
            }), encoding="utf-8")

            provenance = module.verify_source_integrity(root)
            self.assertEqual(provenance["c5_raw_files_verified"], 135)
            self.assertEqual(provenance["c5_rows_expected"], 1)
            self.assertTrue(provenance["aggregate_only"])

            (raw / raw_files[0]["filename"]).write_bytes(b"changed source")
            with self.assertRaisesRegex(module.AnalysisError, "SHA-256 mismatch"):
                module.verify_source_integrity(root)

    def test_builds_descriptive_panel_and_q2_cross_section(self) -> None:
        c5, cov = self.frames()
        c5, cov = module.validate_frames(c5, cov)
        panel = module.build_analysis_frame(c5, cov)
        self.assertEqual(len(panel), self.municipalities * len(module.PERIODS) * 2)
        self.assertTrue((panel["n_teams"] > 0).all())
        self.assertTrue(panel["proportion_optimo"].between(0, 1).all())

        cross_section = module.build_cross_section(panel)
        self.assertEqual(len(cross_section), self.municipalities * 2)
        self.assertEqual(set(cross_section["quadrimester"].astype(str)), {module.PRIMARY_PERIOD})

    def test_descriptive_tables_include_periods_but_do_not_fit_trends(self) -> None:
        c5, cov = self.frames()
        c5, cov = module.validate_frames(c5, cov)
        panel = module.build_analysis_frame(c5, cov)
        distribution, coverage = module.make_descriptive_tables(panel)
        self.assertEqual(set(distribution["quadrimester"]), set(module.PERIODS))
        self.assertEqual(set(distribution["team_type"]), set(module.TEAM_TYPES))
        self.assertEqual(len(coverage), len(module.PERIODS) * len(module.TEAM_TYPES))
        for _, row in distribution.iterrows():
            total = sum(float(row[f"proportion_{category}"]) for category in module.CLASSIFICATIONS)
            self.assertAlmostEqual(total, 1.0, places=8)

    def test_duplicate_c5_keys_are_rejected(self) -> None:
        c5, cov = self.frames()
        c5 = pd.concat([c5, c5.iloc[[0]]], ignore_index=True)
        with self.assertRaisesRegex(module.AnalysisError, "Duplicate C5 aggregate keys"):
            module.validate_frames(c5, cov)

    def test_incomplete_classifications_are_rejected(self) -> None:
        c5, cov = self.frames()
        c5 = c5[
            ~(
                (c5["municipality_ibge_code"] == "1100000")
                & (c5["quadrimester"] == "2026Q2")
                & (c5["team_type"] == "eSF")
                & (c5["classification"] == "Regular")
            )
        ]
        with self.assertRaisesRegex(module.AnalysisError, "all four C5 classes"):
            module.validate_frames(c5, cov)

    def test_unknown_unmatched_municipality_is_rejected(self) -> None:
        c5, cov = self.frames()
        c5.loc[c5.index[0], "municipality_ibge_code"] = "9999999"
        with self.assertRaisesRegex(module.AnalysisError, "has no 2022 covariates"):
            module.validate_frames(c5, cov)

    def test_post_census_municipality_stays_descriptive_but_is_excluded_from_model(self) -> None:
        c5, cov = self.frames()
        new_rows = []
        for team_type in module.TEAM_TYPES:
            for period in module.PERIODS:
                for category, count in (
                    ("Ótimo", 20),
                    ("Bom", 30),
                    ("Suficiente", 10),
                    ("Regular", 5),
                ):
                    new_rows.append({
                        "municipality_ibge_code": "5101837",
                        "municipality_name": "Boa Esperança do Norte - MT",
                        "uf": "MT",
                        "region": "Centro-Oeste",
                        "quadrimester": period,
                        "team_type": team_type,
                        "classification": category,
                        "team_count": count,
                    })
        c5 = pd.concat([c5, pd.DataFrame(new_rows)], ignore_index=True)
        c5, cov = module.validate_frames(c5, cov)
        panel = module.build_analysis_frame(c5, cov)
        new_municipality = panel[panel["municipality_ibge_code"] == "5101837"]
        self.assertEqual(len(new_municipality), len(module.PERIODS) * 2)
        self.assertTrue(new_municipality["income_median_z"].isna().all())
        self.assertFalse(new_municipality["has_2022_covariates"].any())
        cross_section = module.build_cross_section(panel)
        self.assertNotIn("5101837", set(cross_section["municipality_ibge_code"]))

    def test_negative_or_fractional_counts_are_rejected(self) -> None:
        c5, cov = self.frames()
        c5["team_count"] = c5["team_count"].astype(float)
        c5.loc[c5.index[0], "team_count"] = -1
        with self.assertRaisesRegex(module.AnalysisError, "non-negative integer"):
            module.validate_frames(c5, cov)
        c5, cov = self.frames()
        c5["team_count"] = c5["team_count"].astype(float)
        c5.loc[c5.index[0], "team_count"] = 1.5
        with self.assertRaisesRegex(module.AnalysisError, "non-negative integer"):
            module.validate_frames(c5, cov)

    def test_metadata_mismatch_is_rejected(self) -> None:
        c5, cov = self.frames()
        code = str(cov.iloc[0]["municipality_ibge_code"])
        c5.loc[c5["municipality_ibge_code"] == code, "uf"] = "AC"
        with self.assertRaisesRegex(module.AnalysisError, "uf values disagree"):
            module.validate_frames(c5, cov)

    def test_fractional_logit_equal_municipality_model_is_estimable(self) -> None:
        c5, cov = self.frames()
        c5, cov = module.validate_frames(c5, cov)
        panel = module.build_analysis_frame(c5, cov)
        data = module.build_cross_section(panel)
        data = data[data["team_type"] == "eSF"].copy()
        coefficients, status = module.fit_fractional_logit_model(
            data,
            "income_median_z",
            "eSF_median_fractional_test",
        )
        self.assertEqual(status["status"], "estimated")
        self.assertEqual(status["municipality_weighting"], "equal weight per municipality")
        self.assertGreaterEqual(status["n_municipalities"], module.MIN_MUNICIPALITIES_FOR_MODEL)
        self.assertIn("income_z", set(coefficients["term"]))
        income_row = coefficients[coefficients["term"] == "income_z"].iloc[0]
        self.assertTrue(np.isfinite(float(income_row["odds_ratio"])))
        self.assertGreater(float(income_row["ci95_upper_or"]), 0)

    def test_fractional_logit_spline_primary_model_and_marginal_predictions(self) -> None:
        c5, cov = self.frames()
        c5, cov = module.validate_frames(c5, cov)
        panel = module.build_analysis_frame(c5, cov)
        data = module.build_cross_section(panel)
        data = data[data["team_type"] == "eSF"].copy()
        coefficients, status, predictions = module.fit_fractional_spline_model(
            data,
            "income_median_z",
            "median_household_income_pc_2022_brl_nominal",
            "eSF_median_spline_test",
        )
        self.assertEqual(status["status"], "estimated")
        self.assertEqual(status["municipality_weighting"], "equal weight per municipality")
        self.assertEqual(status["income_spline_df"], 4)
        self.assertTrue(0.0 <= status["income_spline_global_wald_p"] <= 1.0)
        self.assertEqual(status["income_spline_nonlinearity_wald_df"], 3)
        self.assertTrue(0.0 <= status["income_spline_nonlinearity_wald_p"] <= 1.0)
        self.assertLess(status["income_linear_projection_relative_error"], 1e-8)
        self.assertGreaterEqual(len(predictions), 100)
        self.assertTrue(
            {5.0, 25.0, 50.0, 75.0, 95.0}.issubset(
                set(predictions["income_percentile"].astype(float))
            )
        )
        income_grid = predictions.sort_values("income_percentile")["income_brl_nominal_2022"].to_numpy(dtype=float)
        self.assertGreaterEqual(len(income_grid), 100)
        self.assertTrue((np.diff(income_grid) >= 0).all())
        self.assertTrue((np.diff(income_grid) > 0).any())
        self.assertTrue(
            predictions["adjusted_mean_municipal_proportion_optimo"].between(0, 1).all()
        )
        self.assertTrue((predictions["ci95_lower"] <= predictions["ci95_upper"]).all())
        global_test = coefficients[
            coefficients["term"] == "income_spline_global_wald_test"
        ].iloc[0]
        self.assertTrue(np.isfinite(float(global_test["wald_chi2"])))
        self.assertGreaterEqual(float(global_test["wald_df"]), 1)
        nonlinear_test = coefficients[
            coefficients["term"] == "income_spline_nonlinearity_wald_test"
        ].iloc[0]
        self.assertEqual(float(nonlinear_test["wald_df"]), 3)
        self.assertTrue(np.isfinite(float(nonlinear_test["wald_chi2"])))

    def test_grouped_binomial_is_team_weighted_sensitivity(self) -> None:
        c5, cov = self.frames()
        c5, cov = module.validate_frames(c5, cov)
        panel = module.build_analysis_frame(c5, cov)
        data = module.build_cross_section(panel)
        data = data[data["team_type"] == "eSF"].copy()
        coefficients, status = module.fit_grouped_binomial_model(
            data,
            "income_median_z",
            "eSF_median_weighted_test",
        )
        self.assertEqual(status["status"], "estimated")
        self.assertEqual(
            status["municipality_weighting"],
            "denominator-weighted by number of classified teams",
        )
        self.assertIn("income_z", set(coefficients["term"]))

    def test_model_refuses_too_few_municipalities(self) -> None:
        c5, cov = self.frames()
        c5, cov = module.validate_frames(c5, cov)
        panel = module.build_analysis_frame(c5, cov)
        data = module.build_cross_section(panel)
        data = data[(data["team_type"] == "eSF") & data["municipality_ibge_code"].isin(
            sorted(set(data["municipality_ibge_code"]))[:10]
        )]
        with self.assertRaisesRegex(module.AnalysisError, "minimum is"):
            module.fit_fractional_logit_model(data, "income_median_z", "small_test")


if __name__ == "__main__":
    unittest.main()
