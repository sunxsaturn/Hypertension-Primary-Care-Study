from __future__ import annotations

import gzip
import importlib.util
import json
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "collect_siaps_c5.py"
SPEC = importlib.util.spec_from_file_location("collect_siaps_c5", SCRIPT)
assert SPEC and SPEC.loader
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class SiapsC5Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.covariates = {
            "355030": {
                "municipality_ibge_code": "3550308",
                "municipality_name": "São Paulo - SP",
                "uf": "SP",
                "region": "Sudeste",
                "population_resident_2022": "11451245",
                "median_household_income_pc_2022_brl_nominal": "1495.00",
                "mean_household_income_pc_2022_brl_nominal": "2999.18",
            }
        }
        self.rows = [
            {
                "nuQuadrimestre": "2026Q2",
                "sgUf": "SP",
                "coMunicipioIbge": "355030",
                "noMunicipioAcentuado": "SÃO PAULO",
                "sgEquipe": "eAP",
                "coTipoIndicador": 104,
                "noIndicador": "Cuidado da Pessoa com Hipertensão",
                "qtdClassificacaoOtimo": 380,
                "qtdClassificacaoBom": 13,
                "qtdClassificacaoSuficiente": 2,
                "qtdClassificacaoRegular": 70,
            },
            {
                "nuQuadrimestre": "2026Q2",
                "sgUf": "SP",
                "coMunicipioIbge": "355030",
                "noMunicipioAcentuado": "SÃO PAULO",
                "sgEquipe": "eSF",
                "coTipoIndicador": 104,
                "noIndicador": "Cuidado da Pessoa com Hipertensão",
                "qtdClassificacaoOtimo": 1231,
                "qtdClassificacaoBom": 461,
                "qtdClassificacaoSuficiente": 0,
                "qtdClassificacaoRegular": 2,
            },
        ]
        self.payload = {
            "conceitoPorIndicadorQualidade": self.rows + [
                {
                    **self.rows[0],
                    "coTipoIndicador": 105,
                    "noIndicador": "Cuidado da Pessoa com Diabetes Mellitus",
                }
            ],
            "classificacaoFinalComponente": [],
            "classificacaoFinalPorDimensaoCvat": [],
            "graficos": [],
        }

    def test_filters_only_c5_rows(self) -> None:
        rows = module.filter_c5_rows(self.payload, "2026Q2")
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(int(row["coTipoIndicador"]) == 104 for row in rows))

    def test_normalizes_six_digit_code_to_full_ibge_and_four_categories(self) -> None:
        rows = module.filter_c5_rows(self.payload, "2026Q2")
        normalized = module.normalize_c5_rows(rows, "2026Q2", self.covariates)
        self.assertEqual(len(normalized), 8)
        self.assertEqual({row["municipality_ibge_code"] for row in normalized}, {"3550308"})
        self.assertEqual({row["team_type"] for row in normalized}, {"eAP", "eSF"})
        self.assertEqual(
            {row["classification"] for row in normalized},
            {"Ótimo", "Bom", "Suficiente", "Regular"},
        )

    def test_post_2022_municipality_has_no_borrowed_2022_covariates(self) -> None:
        municipality = module.POST_CENSUS_MUNICIPALITIES["510183"]
        self.assertEqual(municipality["municipality_ibge_code"], "5101837")
        self.assertEqual(municipality["municipality_name"], "Boa Esperança do Norte - MT")
        self.assertEqual(municipality["uf"], "MT")
        self.assertEqual(municipality["region"], "Centro-Oeste")
        self.assertNotIn("population_resident_2022", municipality)
        self.assertNotIn("median_household_income_pc_2022_brl_nominal", municipality)
        self.assertNotIn("mean_household_income_pc_2022_brl_nominal", municipality)

        row = {
            **self.rows[0],
            "sgUf": "MT",
            "coMunicipioIbge": "510183",
        }
        normalized = module.normalize_c5_rows([row], "2026Q2", {
            **self.covariates,
            "510183": municipality,
        })
        self.assertEqual({item["municipality_ibge_code"] for item in normalized}, {"5101837"})
        self.assertTrue(all(item["municipality_name"] == "Boa Esperança do Norte - MT" for item in normalized))

    def test_state_partition_rejects_cross_state_rows(self) -> None:
        payload = {
            "conceitoPorIndicadorQualidade": [
                {**self.rows[0], "sgUf": "RJ"}
            ]
        }
        with self.assertRaisesRegex(module.SourceValidationError, "another UF"):
            module.prepare_state_export(
                payload, "2026Q2", "SP", self.covariates
            )

    def test_state_partition_accepts_empty_aggregate_response(self) -> None:
        payload = {"conceitoPorIndicadorQualidade": []}
        normalized, filename, compressed, summary = module.prepare_state_export(
            payload, "2026Q2", "SP", self.covariates
        )
        self.assertEqual(normalized, [])
        self.assertTrue(filename.endswith(".json.gz"))
        source = json.loads(gzip.decompress(compressed).decode("utf-8"))
        self.assertEqual(source["records"], [])
        self.assertEqual(summary["c5_rows"], 0)

    def test_state_partition_preserves_only_c5_rows(self) -> None:
        normalized, filename, compressed, summary = module.prepare_state_export(
            self.payload, "2026Q2", "SP", self.covariates
        )
        self.assertEqual(len(normalized), 8)
        source = json.loads(gzip.decompress(compressed).decode("utf-8"))
        self.assertEqual(len(source["records"]), 2)
        self.assertTrue(all(row["coTipoIndicador"] == 104 for row in source["records"]))
        self.assertEqual(summary["municipalities_with_c5"], 1)

    def test_forbidden_identifier_field_is_rejected(self) -> None:
        unsafe = {
            "conceitoPorIndicadorQualidade": [
                {**self.rows[0], "ineEquipe": "123456789"}
            ]
        }
        with self.assertRaisesRegex(module.SourceValidationError, "outside the public aggregate scope"):
            module.filter_c5_rows(unsafe, "2026Q2")

    def test_duplicate_municipality_team_key_is_rejected(self) -> None:
        duplicated = {
            "conceitoPorIndicadorQualidade": [self.rows[0], self.rows[0]]
        }
        rows = module.filter_c5_rows(duplicated, "2026Q2")
        with self.assertRaisesRegex(module.SourceValidationError, "Duplicate SIAPS C5"):
            module.normalize_c5_rows(rows, "2026Q2", self.covariates)

    def test_unknown_six_digit_municipality_is_rejected(self) -> None:
        rows = module.filter_c5_rows(
            {"conceitoPorIndicadorQualidade": [{**self.rows[0], "coMunicipioIbge": "999999"}]},
            "2026Q2",
        )
        with self.assertRaisesRegex(module.SourceValidationError, "no unique match"):
            module.normalize_c5_rows(rows, "2026Q2", self.covariates)

    def test_negative_counts_are_rejected(self) -> None:
        bad = [{**self.rows[0], "qtdClassificacaoOtimo": -1}]
        rows = module.filter_c5_rows({"conceitoPorIndicadorQualidade": bad}, "2026Q2")
        with self.assertRaisesRegex(ValueError, "negative"):
            module.normalize_c5_rows(rows, "2026Q2", self.covariates)

    def test_wrong_period_is_rejected(self) -> None:
        with self.assertRaisesRegex(module.SourceValidationError, "does not match requested periods"):
            module.filter_c5_rows(self.payload, "2025Q3")


if __name__ == "__main__":
    unittest.main()
