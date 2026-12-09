from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "collect_ibge_population.py"
SPEC = importlib.util.spec_from_file_location("collect_ibge_population", SCRIPT)
assert SPEC and SPEC.loader
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class PopulationParserTests(unittest.TestCase):
    def setUp(self) -> None:
        self.payload = [
            {
                "NC": "Nível Territorial (Código)", "NN": "Nível Territorial (Nome)",
                "D1C": "Município (Código)", "D1N": "Município",
                "D2C": "Variável (Código)", "D2N": "Variável",
                "D3C": "Ano (Código)", "D3N": "Ano", "V": "Valor",
            },
            {
                "NC": "N6", "NN": "Município",
                "D1C": "3550308", "D1N": "São Paulo - SP",
                "D2C": "93", "D2N": "População residente",
                "D3C": "2022", "D3N": "2022", "V": "11.451.245",
            },
            {
                "NC": "N6", "NN": "Município",
                "D1C": "3304557", "D1N": "Rio de Janeiro - RJ",
                "D2C": "93", "D2N": "População residente",
                "D3C": "2022", "D3N": "2022", "V": "6.211.223",
            },
        ]

    def test_parse_population(self) -> None:
        rows = module.parse_population_payload(self.payload)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["municipality_ibge_code"], "3304557")
        self.assertEqual(rows[0]["population_resident_2022"], "6211223")

    def test_duplicate_municipality_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "Duplicate population"):
            module.parse_population_payload([self.payload[0], *self.payload[1:], dict(self.payload[1])])

    def test_invalid_code_is_rejected(self) -> None:
        invalid = [dict(row) for row in self.payload]
        invalid[1]["D1C"] = "123"
        with self.assertRaisesRegex(ValueError, "Invalid IBGE code"):
            module.parse_population_payload(invalid)


if __name__ == "__main__":
    unittest.main()
