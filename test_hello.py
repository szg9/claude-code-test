import unittest

from hello import greet


class GreetTest(unittest.TestCase):
    def test_greets_user_by_name(self):
        self.assertEqual(greet("Gergo"), "Hello Gergo")

    def test_strips_surrounding_whitespace_from_name(self):
        self.assertEqual(greet("  Anna  "), "Hello Anna")

    def test_empty_input_returns_hello_world(self):
        self.assertEqual(greet(""), "Hello World")

    def test_whitespace_only_input_returns_hello_world(self):
        self.assertEqual(greet("   "), "Hello World")

    def test_none_input_returns_hello_world(self):
        self.assertEqual(greet(None), "Hello World")


if __name__ == "__main__":
    unittest.main()
