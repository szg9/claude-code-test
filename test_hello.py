import unittest

from hello import farewell, greet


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


if __name__ == "__main__":
    unittest.main()
