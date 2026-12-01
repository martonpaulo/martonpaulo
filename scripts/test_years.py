"""The year count turns over in the start month, as the site's yearsWorked does (#7)."""

import datetime as dt
import unittest

from years import years_worked


class YearsWorked(unittest.TestCase):
    def test_turns_over_in_the_start_month(self):
        self.assertEqual(years_worked(dt.date(2026, 10, 31)), 6)
        self.assertEqual(years_worked(dt.date(2026, 11, 1)), 7)
        self.assertEqual(years_worked(dt.date(2027, 10, 31)), 7)
        self.assertEqual(years_worked(dt.date(2027, 11, 1)), 8)


if __name__ == "__main__":
    unittest.main()
