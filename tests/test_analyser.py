import unittest
from analytics.analyser import SleepAnalyser

class TestSleepAnalyser(unittest.TestCase):
    def setUp(self):

        self.sample = [
            {"GPA": "3.0", "sleep_hours": "5", "mental_stress_level": "8"},
            {"GPA": "3.5", "sleep_hours": "7", "mental_stress_level": "4"},
            {"GPA": "2.8", "sleep_hours": "4", "mental_stress_level": "9"},
            {"GPA": "3.8", "sleep_hours": "8", "mental_stress_level": "2"},
            {"GPA": "3.2", "sleep_hours": "6", "mental_stress_level": "5"}
        ]
        self.analyser = SleepAnalyser(self.sample)

    def test_result_is_not_empty(self):
        self.analyser.analyse()
        self.assertNotEqual(self.analyser.result, {})

    def test_total_students(self):
        self.analyser.analyse()
        self.assertEqual(len(self.analyser.students), 5)

    def test_result_has_required_keys(self):
        self.analyser.analyse()
        self.assertIn("low_sleep", self.analyser.result)
        self.assertIn("high_sleep", self.analyser.result)
        self.assertIn("gpa_difference", self.analyser.result)
        self.assertIn("total_students", self.analyser.result)

    def test_analyse_twice(self):
        self.analyser.analyse()
        res1 = self.analyser.result.copy()
        self.analyser.analyse()
        self.assertEqual(self.analyser.result, res1)

if __name__ == '__main__':
    unittest.main()

#test_analyse_twice (tests.test_analyser.TestSleepAnalyser.test_analyse_twice) ... ok
#test_result_has_required_keys (tests.test_analyser.TestSleepAnalyser.test_result_has_required_keys) ... ok
#test_result_is_not_empty (tests.test_analyser.TestSleepAnalyser.test_result_is_not_empty) ... ok
#test_total_students (tests.test_analyser.TestSleepAnalyser.test_total_students) ... ok