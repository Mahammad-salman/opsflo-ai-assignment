
import sys
from pathlib import Path
import unittest

# Add the parent folder to Python's module search path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from models import MaintenanceResult
from database import initialize_database, save_complaint, get_all_complaints


class TestMaintenanceAgent(unittest.TestCase):

    def test_valid_electrical_result(self):
        result = MaintenanceResult(
            complaint="Motor overheating and machine stopped",
            category="Electrical",
            priority="High",
            explanation="Possible serious electrical or motor issue."
        )

        self.assertEqual(result.category, "Electrical")
        self.assertEqual(result.priority, "High")

    def test_valid_mechanical_result(self):
        result = MaintenanceResult(
            complaint="Conveyor belt vibrating",
            category="Mechanical",
            priority="Medium",
            explanation="Possible mechanical malfunction."
        )

        self.assertEqual(result.category, "Mechanical")
        self.assertEqual(result.priority, "Medium")

    def test_invalid_category_rejected(self):
        with self.assertRaises(ValueError):
            MaintenanceResult(
                complaint="Motor issue",
                category="Plumbing",
                priority="High",
                explanation="Invalid category."
            )

    def test_invalid_priority_rejected(self):
        with self.assertRaises(ValueError):
            MaintenanceResult(
                complaint="Motor issue",
                category="Electrical",
                priority="Critical",
                explanation="Invalid priority."
            )

    def test_empty_complaint_rejected(self):
        with self.assertRaises(ValueError):
            MaintenanceResult(
                complaint="",
                category="Unknown",
                priority="Low",
                explanation="Empty complaint."
            )

    def test_database_initialization(self):
        initialize_database()
        records = get_all_complaints()
        self.assertIsInstance(records, list)

    def test_database_save(self):
        initialize_database()

        result = MaintenanceResult(
            complaint="Test complaint for database",
            category="Mechanical",
            priority="Low",
            explanation="Testing database persistence."
        )

        record_id = save_complaint(result)

        self.assertIsInstance(record_id, int)
        self.assertGreater(record_id, 0)


if __name__ == "__main__":
    unittest.main()
