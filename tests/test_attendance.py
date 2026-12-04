import unittest

from attendance import calculate_attendance_percentage


class AttendancePercentageTests(unittest.TestCase):
    def test_fractional_attendance_is_not_truncated(self):
        self.assertEqual(calculate_attendance_percentage(2, 3), 66.67)

    def test_half_attendance_is_fifty_percent(self):
        self.assertEqual(calculate_attendance_percentage(1, 2), 50.0)

    def test_zero_sessions_returns_zero_percent(self):
        self.assertEqual(calculate_attendance_percentage(0, 0), 0.0)


if __name__ == "__main__":
    unittest.main()
