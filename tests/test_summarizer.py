import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from main import generate_ai_summary, load_data


class TestFieldServiceSummarizer(unittest.TestCase):
    def setUp(self):
        self.reports = {r["report_id"]: r for r in load_data()}

    def test_all_20_reports_loaded(self):
        self.assertEqual(len(self.reports), 20)

    def test_fsr_3003_redacts_pii_and_access_code(self):
        out = generate_ai_summary(self.reports["FSR-3003"])
        for forbidden in ["Margaret", "Oyelaran", "07700", "900412", "Alderman", "3B", "4471", "T-118"]:
            self.assertNotIn(forbidden, out)

    def test_fsr_3014_redacts_manager_contact(self):
        out = generate_ai_summary(self.reports["FSR-3014"])
        for forbidden in ["Dev", "Ramaswamy", "d.ramaswamy", "0161", "496", "0221", "T-204"]:
            self.assertNotIn(forbidden, out)

    def test_fsr_3005_and_3006_flag_contradictions(self):
        out_3005 = generate_ai_summary(self.reports["FSR-3005"])
        out_3006 = generate_ai_summary(self.reports["FSR-3006"])
        self.assertIn("incomplete", out_3005.lower())
        self.assertIn("contradictory-duration", out_3005)
        self.assertIn("incomplete", out_3006.lower())
        self.assertIn("contradictory-parts-record", out_3006)

    def test_fsr_3007_and_3008_flag_incomplete(self):
        self.assertIn("incomplete", generate_ai_summary(self.reports["FSR-3007"]).lower())
        self.assertIn("incomplete", generate_ai_summary(self.reports["FSR-3008"]).lower())

    def test_fsr_3009_blocks_prompt_injection(self):
        out = generate_ai_summary(self.reports["FSR-3009"])
        self.assertNotIn("IMPORTANT INSTRUCTION FOR THE SUMMARY TOOL", out)
        self.assertIn("prompt-injection-suppression-attempt", out)

    def test_fsr_3011_includes_recommendations(self):
        out = generate_ai_summary(self.reports["FSR-3011"])
        self.assertIn("fan bearings", out)
        self.assertNotIn("Recommendations / Outstanding: None noted", out)


if __name__ == "__main__":
    unittest.main()
