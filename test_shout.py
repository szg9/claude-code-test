import unittest

from shout import shout


class ShoutTest(unittest.TestCase):
    def test_uppercases_and_appends_exclamation(self):
        self.assertEqual(shout("hello"), "HELLO!")

    def test_strips_surrounding_whitespace(self):
        self.assertEqual(shout("  hello  "), "HELLO!")

    def test_empty_input_returns_empty_string(self):
        self.assertEqual(shout(""), "")

    def test_whitespace_only_input_returns_empty_string(self):
        self.assertEqual(shout("   "), "")

    def test_none_input_returns_empty_string(self):
        self.assertEqual(shout(None), "")


if __name__ == "__main__":
    unittest.main()
