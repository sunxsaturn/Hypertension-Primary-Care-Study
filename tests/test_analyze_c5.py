from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

import pandas as pd

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "analyze_c5.py"
SPEC = importlib.util.spec_from_file_location("analyze_c5", SCRIPT)
assert SPEC and SPEC.loader
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class C5AnalysisInputTests(unittest.TestCase):
    def setUp(self) -> None:
        self.c5_rows = []
        self.covariate_rows = []
        for code, name, uf, region, median, mean, population in (
            ("3550308", "São Paulo", "SP", "Sudeste", 1495.0, 2999.18, 11451245),
            ("3304557", "Rio de Janeiro", "RJ", "Sudeste", 1200.0, 2100.0, 6211223),
        ):
            self.covariate_rows.append({
                "municipality_ibge_code": code,
                "municipality_name": name,
                "uf": uf,
                "region": region,
                "population_resident_2022": population,
                "median_household_income_pc_2022_brl_nominal": median,
                "mean_household_income_pc_2022_brl_nominal": mean,
            })
            for team_type in ("eSF", "eAP"):
                for category, count in (
                    ("Ótimo", 10),
                    ("Bom", 5),
                    ("Suficiente", 2),
                    ("Regular", 1),
                ):
                    self.c5_rows.append({
                        "municipality_ibge_code": code,
                        "municipality_name": name,
                        "uf": uf,
                        "region": region,
                        "quadrimester": "2025Q1",
                        "team_type": team_type,
                        "classification": category,
                        "team_count": count,
                    })

    def frames(self):
        return pd.DataFrame(self.c5_rows), pd.DataFrame(self.covariate_rows)

    def test_build_analysis_frame_uses_grouped_counts_and_exact_join(self) -> None:
        c5, cov = self.frames()
        c5, cov = module.validate_frames(c5, cov)
        frame = module.build_analysis_frame(c5, cov)
        self.assertEqual(len(frame), 4)
        self.assertEqual(int(frame.iloc[0]["n_teams"]), 18)
        self.assertEqual(int(frame.iloc[0]["n_optimo"]), 10)
        self.assertAlmostEqual(float(frame.iloc[0]["proportion_optimo"]), 10 / 18)
        self.assertAlmostEqual(float(cov["income_median_z"].mean()), 0.0, places=8)

    def test_duplicate_c5_keys_are_rejected(self) -> None:
        c5, cov = self.frames()
        c5 = pd.concat([c5, c5.iloc[[0]]], ignore_index=True)
        with self.assertRaisesRegex(module.AnalysisError, "Duplicate C5 aggregate keys"):
            module.validate_frames(c5, cov)

    def test_incomplete_classifications_are_rejected(self) -> None:
        c5, cov = self.frames()
        c5 = c5[
            ~(
                (c5["municipality_ibge_code"] == "3550308")
                & (c5["classification"] == "Regular")
            )
        ]
        with self.assertRaisesRegex(module.AnalysisError, "all four mutually exclusive"):
            module.validate_frames(c5, cov)

    def test_unmatched_ibge_code_is_rejected(self) -> None:
        c5, cov = self.frames()
        c5.loc[c5["municipality_ibge_code"] == "3550308", "municipality_ibge_code"] = "9999999"
        with self.assertRaisesRegex(module.AnalysisError, "has no 2022 covariates"):
            module.validate_frames(c5, cov)

    def test_post_2022_municipality_is_kept_descriptively_without_2022_covariates(self) -> None:
        c5, cov = self.frames()
        for team_type in ("eSF", "eAP"):
            for category, count in (
                ("Ótimo", 3),
                ("Bom", 2),
                ("Suficiente", 1),
                ("Regular", 0),
            ):
                c5 = pd.concat([
                    c5,
                    pd.DataFrame([{
                        "municipality_ibge_code": "5101837",
                        "municipality_name": "Boa Esperança do Norte - MT",
                        "uf": "MT",
                        "region": "Centro-Oeste",
                        "quadrimester": "2025Q1",
                        "team_type": team_type,
                        "classification": category,
                        "team_count": count,
                    }]),
                ], ignore_index=True)

        c5, cov = module.validate_frames(c5, cov)
        frame = module.build_analysis_frame(c5, cov)
        new_municipality = frame[frame["municipality_ibge_code"] == "5101837"]
        self.assertEqual(len(new_municipality), 2)
        self.assertTrue(new_municipality["income_median_z"].isna().all())
        self.assertTrue(new_municipality["population_resident_2022"].isna().all())
        self.assertFalse(new_municipality["has_2022_covariates"].any())
        self.assertEqual(
            set(new_municipality["municipality_name"]),
            {"Boa Esperança do Norte - MT"},
        )
        self.assertTrue(frame[frame["municipality_ibge_code"] == "3550308"]["has_2022_covariates"].all())

    def test_negative_or_fractional_team_counts_are_rejected(self) -> None:
        c5, cov = self.frames()
        c5.loc[c5.index[0], "team_count"] = -1
        with self.assertRaisesRegex(module.AnalysisError, "non-negative integer"):
            module.validate_frames(c5, cov)
        c5, cov = self.frames()
        c5.loc[c5.index[0], "team_count"] = 1.5
        with self.assertRaisesRegex(module.AnalysisError, "non-negative integer"):
            module.validate_frames(c5, cov)

    def test_metadata_mismatch_is_rejected(self) -> None:
        c5, cov = self.frames()
        cov.loc[cov["municipality_ibge_code"] == "3550308", "uf"] = "RJ"
        with self.assertRaisesRegex(module.AnalysisError, "uf values disagree"):
            module.validate_frames(c5, cov)


if __name__ == "__main__":
    unittest.main()
