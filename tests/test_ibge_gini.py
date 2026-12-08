from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "collect_ibge_gini.py"
SPEC = importlib.util.spec_from_file_location("collect_ibge_gini", SCRIPT)
assert SPEC and SPEC.loader
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class GiniParserTests(unittest.TestCase):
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
                "V": "Valor",
            },
            {
                "NC": "6", "NN": "Município",
                "D1C": "3550308", "D1N": "São Paulo",
                "D2C": "13418", "D2N": "Índice de Gini da distribuição do rendimento",
                "D3C": "2022", "D3N": "2022", "V": "0.52",
            },
            {
                "NC": "6", "NN": "Município",
                "D1C": "3304557", "D1N": "Rio de Janeiro",
                "D2C": "13418", "D2N": "Índice de Gini da distribuição do rendimento",
                "D3C": "2022", "D3N": "2022", "V": "...",
            },
        ]

    def test_parse_gini_by_sidra_header(self) -> None:
        metadata, rows = module.parse_gini_rows(self.payload)
        self.assertEqual(metadata["variable_id"], "13418")
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["municipality_ibge_code"], "3304557")
        self.assertEqual(rows[0]["gini_household_income_pc_2022"], "")
        self.assertEqual(rows[1]["gini_household_income_pc_2022"], "0.52000000")

    def test_reject_duplicate_municipality_rows(self) -> None:
        duplicate = self.payload + [dict(self.payload[-2])]
        with self.assertRaisesRegex(ValueError, "Duplicate municipality"):
            module.parse_gini_rows(duplicate)

    def test_reject_gini_outside_unit_interval(self) -> None:
        invalid = [dict(row) for row in self.payload]
        invalid[1]["V"] = "1.2"
        with self.assertRaisesRegex(ValueError, "outside"):
            module.parse_gini_rows(invalid)

    def test_reject_ambiguous_gini_variables(self) -> None:
        invalid = [dict(row) for row in self.payload]
        extra = dict(invalid[1])
        extra["D2C"] = "99999"
        invalid.append(extra)
        with self.assertRaisesRegex(ValueError, "exactly one Gini"):
            module.parse_gini_rows(invalid)


if __name__ == "__main__":
    unittest.main()
