import io
import unittest
from contextlib import redirect_stdout
from datetime import datetime
from unittest.mock import patch

from hello import farewell, greet, main
from whisper import whisper


class GreetTest(unittest.TestCase):
    MORNING = datetime(2026, 8, 13, 9, 0)
    EVENING = datetime(2026, 8, 13, 18, 0)

    def test_greets_user_by_name(self):
        self.assertEqual(greet("Gergo", now=self.MORNING), "Good morning, Hello Gergo")

    def test_strips_surrounding_whitespace_from_name(self):
        self.assertEqual(greet("  Anna  ", now=self.MORNING), "Good morning, Hello Anna")

    def test_empty_input_returns_hello_world(self):
        self.assertEqual(greet("", now=self.MORNING), "Good morning, Hello World")

    def test_whitespace_only_input_returns_hello_world(self):
        self.assertEqual(greet("   ", now=self.MORNING), "Good morning, Hello World")

    def test_none_input_returns_hello_world(self):
        self.assertEqual(greet(None, now=self.MORNING), "Good morning, Hello World")

    def test_evening_prefix_after_noon(self):
        self.assertEqual(greet("Gergo", now=self.EVENING), "Good evening, Hello Gergo")

    def test_noon_is_evening(self):
        noon = datetime(2026, 8, 13, 12, 0)
        self.assertEqual(greet("Gergo", now=noon), "Good evening, Hello Gergo")

    def test_uses_real_clock_when_now_not_injected(self):
        result = greet("Gergo")
        self.assertTrue(
            result in ("Good morning, Hello Gergo", "Good evening, Hello Gergo")
        )


class FarewellTest(unittest.TestCase):
    def test_bids_farewell_by_name(self):
        self.assertEqual(farewell("Gergo"), "Goodbye Gergo")

    def test_strips_surrounding_whitespace_from_name(self):
        self.assertEqual(farewell("  Anna  "), "Goodbye Anna")

    def test_empty_input_returns_goodbye_world(self):
        self.assertEqual(farewell(""), "Goodbye World")

    def test_whitespace_only_input_returns_goodbye_world(self):
        self.assertEqual(farewell("   "), "Goodbye World")

    def test_none_input_returns_goodbye_world(self):
        self.assertEqual(farewell(None), "Goodbye World")

    def test_custom_parting_word(self):
        self.assertEqual(farewell("Gergo", parting="Farewell"), "Farewell Gergo")

    def test_omitting_parting_keeps_goodbye(self):
        self.assertEqual(farewell("Gergo"), "Goodbye Gergo")

    def test_blank_parting_falls_back_to_goodbye(self):
        self.assertEqual(farewell("Gergo", parting=""), "Goodbye Gergo")

    def test_whitespace_only_parting_falls_back_to_goodbye(self):
        self.assertEqual(farewell("Gergo", parting="   "), "Goodbye Gergo")

    def test_custom_parting_word_is_stripped(self):
        self.assertEqual(farewell("Gergo", parting="  Farewell  "), "Farewell Gergo")

    def test_custom_parting_with_blank_name(self):
        self.assertEqual(farewell("", parting="Farewell"), "Farewell World")


class MainTest(unittest.TestCase):
    def _run_main_with_input(self, name: str) -> list[str]:
        out = io.StringIO()
        with patch("builtins.input", return_value=name), redirect_stdout(out):
            main()
        return out.getvalue().splitlines()

    def test_prints_greeting_then_farewell_for_same_name(self):
        lines = self._run_main_with_input("Anna")
        self.assertEqual(len(lines), 3)
        self.assertTrue(lines[0].endswith("Hello Anna"), lines[0])
        self.assertEqual(lines[1], "Goodbye Anna")

    def test_prints_whispered_aside_after_farewell(self):
        lines = self._run_main_with_input("Anna")
        self.assertEqual(lines[2], whisper("see you soon"))
        self.assertEqual(lines[2], "(see you soon)")


if __name__ == "__main__":
    unittest.main()
