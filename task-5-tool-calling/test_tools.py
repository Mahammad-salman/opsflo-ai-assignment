import unittest

from functions import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)

from executor import execute_tool


class TestMaintenanceTools(unittest.TestCase):

    def test_calculate_downtime(self):
        result = calculate_downtime(5, 2000)

        self.assertEqual(result["total_downtime_cost"], 10000)

    def test_estimate_repair_cost(self):
        result = estimate_repair_cost(5000, 3000)

        self.assertEqual(result["total_repair_cost"], 8000)

    def test_generate_summary(self):
        report = (
            "Motor overheated. Fan was replaced. "
            "Equipment returned to normal operation."
        )

        result = generate_summary(report)

        self.assertIn("Motor overheated", result["summary"])

    def test_negative_downtime_rejected(self):
        result = execute_tool(
            "calculate_downtime",
            {
                "hours": -5,
                "cost_per_hour": 2000
            }
        )

        self.assertFalse(result["success"])

    def test_unknown_tool_rejected(self):
        result = execute_tool(
            "delete_database",
            {}
        )

        self.assertFalse(result["success"])

    def test_missing_argument_rejected(self):
        result = execute_tool(
            "calculate_downtime",
            {
                "hours": 5
            }
        )

        self.assertFalse(result["success"])

    def test_empty_summary_rejected(self):
        result = execute_tool(
            "generate_summary",
            {
                "report_text": "   "
            }
        )

        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main(verbosity=2)