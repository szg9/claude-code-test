import unittest

from whisper import whisper


class WhisperTest(unittest.TestCase):
    def test_lowercases_and_wraps_in_parentheses(self):
        self.assertEqual(whisper("Hello"), "(hello)")

    def test_strips_surrounding_whitespace(self):
        self.assertEqual(whisper("  Hello  "), "(hello)")

    def test_empty_input_returns_empty_string(self):
        self.assertEqual(whisper(""), "")

    def test_whitespace_only_input_returns_empty_string(self):
        self.assertEqual(whisper("   "), "")

    def test_none_input_returns_empty_string(self):
        self.assertEqual(whisper(None), "")


if __name__ == "__main__":
    unittest.main()
