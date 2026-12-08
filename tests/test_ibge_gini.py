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
                "id": "13418",
                "variavel": "Índice de Gini da distribuição do rendimento",
                "unidade": "Índice",
                "resultados": [{
                    "classificacoes": [],
                    "series": [
                        {
                            "localidade": {
                                "id": "3550308",
                                "nome": "São Paulo",
                                "nivel": {"id": "N6", "nome": "Município"},
                            },
                            "serie": {"2022": "0.52"},
                        },
                        {
                            "localidade": {
                                "id": "3304557",
                                "nome": "Rio de Janeiro",
                                "nivel": {"id": "N6", "nome": "Município"},
                            },
                            "serie": {"2022": "..."},
                        },
                    ],
                }],
            }
        ]

    def test_parse_municipal_gini(self) -> None:
        metadata, rows = module.parse_gini_rows(self.payload)
        self.assertEqual(metadata["variable_id"], "13418")
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["municipality_ibge_code"], "3304557")
        self.assertEqual(rows[0]["gini_household_income_pc_2022"], "")
        self.assertEqual(rows[1]["gini_household_income_pc_2022"], "0.52000000")

    def test_duplicate_municipality_rows_are_rejected(self) -> None:
        duplicate = [{
            **self.payload[0],
            "resultados": [{
                "classificacoes": [],
                "series": self.payload[0]["resultados"][0]["series"] + [
                    dict(self.payload[0]["resultados"][0]["series"][0])
                ],
            }],
        }]
        with self.assertRaisesRegex(ValueError, "Duplicate municipality"):
            module.parse_gini_rows(duplicate)

    def test_gini_outside_unit_interval_is_rejected(self) -> None:
        invalid = [{
            **self.payload[0],
            "resultados": [{
                "classificacoes": [],
                "series": [dict(self.payload[0]["resultados"][0]["series"][0], serie={"2022": "1.2"})],
            }],
        }]
        with self.assertRaisesRegex(ValueError, "outside"):
            module.parse_gini_rows(invalid)

    def test_unexpected_variable_label_is_rejected(self) -> None:
        invalid = [dict(self.payload[0], variavel="População residente")]
        with self.assertRaisesRegex(ValueError, "not labelled as Gini"):
            module.parse_gini_rows(invalid)


if __name__ == "__main__":
    unittest.main()
