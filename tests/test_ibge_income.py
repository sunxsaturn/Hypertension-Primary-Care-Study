from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "collect_ibge_income.py"
SPEC = importlib.util.spec_from_file_location("collect_ibge_income", SCRIPT)
assert SPEC and SPEC.loader
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class IncomeParserTests(unittest.TestCase):
    def setUp(self) -> None:
        self.payload = [
            {
                "NC": "Nível Territorial (Código)",
                "NN": "Nível Territorial",
                "D1C": "Município (Código)",
                "D1N": "Município",
                "D2C": "Variável (Código)",
                "D2N": "Variável",
                "D3C": "Ano (Código)",
                "D3N": "Ano",
                "D4C": "Sexo (Código)",
                "D4N": "Sexo",
                "D5C": "Cor ou raça (Código)",
                "D5N": "Cor ou raça",
                "D6C": "Grupo de idade (Código)",
                "D6N": "Grupo de idade",
                "V": "Valor",
            },
            {
                "NC": "N6", "NN": "Município",
                "D1C": "3550308", "D1N": "São Paulo",
                "D2C": "13431", "D2N": "Valor do rendimento nominal médio mensal domiciliar per capita",
                "D3C": "2022", "D3N": "2022",
                "D4C": "6794", "D4N": "Total",
                "D5C": "95251", "D5N": "Total",
                "D6C": "95253", "D6N": "Total",
                "V": "2100.00",
            },
            {
                "NC": "N6", "NN": "Município",
                "D1C": "3550308", "D1N": "São Paulo",
                "D2C": "13534", "D2N": "Valor do rendimento nominal mediano mensal domiciliar per capita",
                "D3C": "2022", "D3N": "2022",
                "D4C": "6794", "D4N": "Total",
                "D5C": "95251", "D5N": "Total",
                "D6C": "95253", "D6N": "Total",
                "V": "1450.00",
            },
            {
                "NC": "N6", "NN": "Município",
                "D1C": "3304557", "D1N": "Rio de Janeiro",
                "D2C": "13431", "D2N": "Valor do rendimento nominal médio mensal domiciliar per capita",
                "D3C": "2022", "D3N": "2022",
                "D4C": "6794", "D4N": "Total",
                "D5C": "95251", "D5N": "Total",
                "D6C": "95253", "D6N": "Total",
                "V": "...",
            },
            {
                "NC": "N6", "NN": "Município",
                "D1C": "3304557", "D1N": "Rio de Janeiro",
                "D2C": "13534", "D2N": "Valor do rendimento nominal mediano mensal domiciliar per capita",
                "D3C": "2022", "D3N": "2022",
                "D4C": "6794", "D4N": "Total",
                "D5C": "95251", "D5N": "Total",
                "D6C": "95253", "D6N": "Total",
                "V": "1300.00",
            },
        ]

    def test_parse_mean_and_median_income(self) -> None:
        labels, rows = module.parse_income_rows(self.payload)
        self.assertIn("13431", labels)
        self.assertIn("13534", labels)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["municipality_ibge_code"], "3304557")
        self.assertEqual(rows[0]["mean_household_income_pc_2022_brl_nominal"], "")
        self.assertEqual(rows[0]["median_household_income_pc_2022_brl_nominal"], "1300.00")
        self.assertEqual(rows[1]["mean_household_income_pc_2022_brl_nominal"], "2100.00")
        self.assertEqual(rows[1]["median_household_income_pc_2022_brl_nominal"], "1450.00")

    def test_duplicate_variable_value_is_rejected(self) -> None:
        invalid = [self.payload[0], *self.payload[1:], dict(self.payload[2])]
        with self.assertRaisesRegex(ValueError, "Duplicate median"):
            module.parse_income_rows(invalid)

    def test_negative_income_is_rejected(self) -> None:
        invalid = [dict(row) for row in self.payload]
        invalid[1]["V"] = "-1"
        with self.assertRaisesRegex(ValueError, "Invalid mean"):
            module.parse_income_rows(invalid)

    def test_non_total_classifications_are_rejected(self) -> None:
        invalid = [dict(row) for row in self.payload]
        invalid[1]["D5C"] = "2776"
        with self.assertRaisesRegex(ValueError, "Non-total race"):
            module.parse_income_rows(invalid)


if __name__ == "__main__":
    unittest.main()
