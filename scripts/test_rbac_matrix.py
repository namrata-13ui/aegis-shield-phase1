import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = ROOT / "06_Templates" / "rbac_matrix_completed.csv"
ROLES = ["ADMIN", "HR", "MANAGER", "EMPLOYEE"]
VALID = {"Yes", "No", "Own"}

class TestRBACMatrix(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with CSV_FILE.open(encoding="utf-8-sig", newline="") as f:
            cls.rows = list(csv.DictReader(f))

    def test_matrix_not_empty(self):
        self.assertGreater(len(self.rows), 0)

    def test_permission_values_valid(self):
        for row in self.rows:
            for role in ROLES:
                with self.subTest(action=row.get("Action"), role=role):
                    self.assertIn(row[role], VALID)

    def test_yes_permissions_have_justifications(self):
        column = "Justification for Yes / scope"
        self.assertIn(column, self.rows[0])
        for row in self.rows:
            if any(row[role] == "Yes" for role in ROLES):
                with self.subTest(action=row.get("Action")):
                    self.assertTrue(row[column].strip())

if __name__ == "__main__":
    unittest.main()
