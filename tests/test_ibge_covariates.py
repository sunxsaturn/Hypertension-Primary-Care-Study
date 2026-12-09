from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "prepare_ibge_covariates.py"
SPEC = importlib.util.spec_from_file_location("prepare_ibge_covariates", SCRIPT)
assert SPEC and SPEC.loader
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class CovariateMergeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.income = {
            "3550308": {
                "municipality_ibge_code": "3550308",
                "municipality_name": "São Paulo - SP",
                "median_household_income_pc_2022_brl_nominal": "1500.00",
                "mean_household_income_pc_2022_brl_nominal": "2500.00",
            },
        }
        self.population = {
            "3550308": {
                "municipality_ibge_code": "3550308",
                "municipality_name": "Sao Paulo - SP",
                "population_resident_2022": "11451245",
            },
        }

    def test_join_by_ibge_code_and_map_region(self) -> None:
        rows = module.merge_covariates(self.income, self.population)
        self.assertEqual(rows[0]["uf"], "SP")
        self.assertEqual(rows[0]["region"], "Sudeste")
        self.assertEqual(rows[0]["population_resident_2022"], "11451245")

    def test_coverage_mismatch_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "coverage differs"):
            module.merge_covariates(self.income, {})

    def test_mismatched_municipality_names_are_rejected(self) -> None:
        pop = {
            "3550308": {
                "municipality_ibge_code": "3550308",
                "municipality_name": "Campinas - SP",
                "population_resident_2022": "11451245",
            },
        }
        with self.assertRaisesRegex(ValueError, "name mismatch"):
            module.merge_covariates(self.income, pop)


if __name__ == "__main__":
    unittest.main()
