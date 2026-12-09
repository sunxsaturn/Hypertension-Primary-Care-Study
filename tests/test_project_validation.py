from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_project.py"
SPEC = importlib.util.spec_from_file_location("validate_project", SCRIPT)
assert SPEC and SPEC.loader
validate_project = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validate_project)


class ValidationTests(unittest.TestCase):
    def write_csv(self, path: Path, header: list[str], rows: list[list[str]]) -> None:
        import csv
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(header)
            writer.writerows(rows)

    def test_layout_is_complete(self) -> None:
        self.assertEqual(validate_project.validate_layout(), [])

    def test_valid_aggregate_data(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "valid.csv"
            header = [
                "municipality_ibge_code", "municipality_name", "uf", "region",
                "quadrimester", "team_type", "classification", "team_count",
            ]
            self.write_csv(path, header, [
                ["3550308", "São Paulo", "SP", "Sudeste", "2025.1", "eSF", "Ótimo", "12"],
                ["3550308", "São Paulo", "SP", "Sudeste", "2025.1", "eSF", "Bom", "3"],
                ["3550308", "São Paulo", "SP", "Sudeste", "2025.1", "eSF", "Suficiente", "0"],
                ["3550308", "São Paulo", "SP", "Sudeste", "2025.1", "eSF", "Regular", "0"],
            ])
            self.assertEqual(validate_project.validate_data(path), [])

    def test_person_level_columns_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "unsafe.csv"
            header = [
                "municipality_ibge_code", "municipality_name", "uf", "region",
                "quadrimester", "team_type", "classification", "team_count", "patient_id",
            ]
            self.write_csv(path, header, [
                ["3550308", "São Paulo", "SP", "Sudeste", "2025.1", "eSF", "Ótimo", "12", "123"],
            ])
            errors = validate_project.validate_data(path)
            self.assertTrue(any("Forbidden person-level columns" in error for error in errors))

    def test_duplicate_aggregate_key_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.csv"
            header = [
                "municipality_ibge_code", "municipality_name", "uf", "region",
                "quadrimester", "team_type", "classification", "team_count",
            ]
            row = ["3550308", "São Paulo", "SP", "Sudeste", "2025.1", "eSF", "Ótimo", "12"]
            self.write_csv(path, header, [row, row])
            errors = validate_project.validate_data(path)
            self.assertTrue(any("duplicate aggregate key" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
