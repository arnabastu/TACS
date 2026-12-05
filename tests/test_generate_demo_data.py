import unittest

from generate_demo_data import generate_scenario_data


class TestGenerateScenarioData(unittest.TestCase):

    def test_default_generation(self):
        df = generate_scenario_data("normal")
        self.assertEqual(len(df), 288)

    def test_zero_hours(self):
        with self.assertRaises(ValueError):
            generate_scenario_data("normal", hours=0)

    def test_negative_hours(self):
        with self.assertRaises(ValueError):
            generate_scenario_data("normal", hours=-1)

    def test_zero_sample_rate(self):
        with self.assertRaises(ValueError):
            generate_scenario_data("normal", sample_rate_minutes=0)

    def test_negative_sample_rate(self):
        with self.assertRaises(ValueError):
            generate_scenario_data("normal", sample_rate_minutes=-5)

    def test_non_integer_sample_rate(self):
        with self.assertRaises(ValueError):
            generate_scenario_data("normal", sample_rate_minutes=2.5)

    def test_uneven_sample_rate(self):
        with self.assertRaises(ValueError):
            generate_scenario_data(
                "normal", hours=1, sample_rate_minutes=7
            )


if __name__ == "__main__":
    unittest.main()