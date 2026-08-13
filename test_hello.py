import unittest
from datetime import datetime

from hello import greet

MORNING = datetime(2026, 8, 13, 9, 0)
EVENING = datetime(2026, 8, 13, 18, 0)


class GreetTest(unittest.TestCase):
    def test_greets_user_by_name_with_morning_prefix(self):
        self.assertEqual(greet("Gergo", now=MORNING), "Good morning, Hello Gergo")

    def test_greets_user_by_name_with_evening_prefix(self):
        self.assertEqual(greet("Gergo", now=EVENING), "Good evening, Hello Gergo")

    def test_strips_surrounding_whitespace_from_name(self):
        self.assertEqual(greet("  Anna  ", now=MORNING), "Good morning, Hello Anna")

    def test_empty_input_returns_hello_world(self):
        self.assertEqual(greet("", now=MORNING), "Good morning, Hello World")

    def test_whitespace_only_input_returns_hello_world(self):
        self.assertEqual(greet("   ", now=EVENING), "Good evening, Hello World")

    def test_none_input_returns_hello_world(self):
        self.assertEqual(greet(None, now=EVENING), "Good evening, Hello World")

    def test_noon_is_evening(self):
        noon = datetime(2026, 8, 13, 12, 0)
        self.assertEqual(greet("Gergo", now=noon), "Good evening, Hello Gergo")

    def test_defaults_to_real_clock_when_now_omitted(self):
        # Should not raise and should carry a time-of-day prefix.
        result = greet("Gergo")
        self.assertTrue(
            result.startswith("Good morning, ") or result.startswith("Good evening, ")
        )


if __name__ == "__main__":
    unittest.main()
