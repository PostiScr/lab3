"""Тесты проверки размеров окна."""
import unittest

from window_settings import (
    DEFAULT_HEIGHT,
    DEFAULT_WIDTH,
    WindowSizeError,
    parse_size,
    validate_size,
)


class TestParseSize(unittest.TestCase):
    """Разбор строки размера."""

    def test_valid(self):
        self.assertEqual(parse_size("500 400"), (500, 400))
        self.assertEqual(parse_size("  800   600 "), (800, 600))

    def test_empty(self):
        with self.assertRaises(WindowSizeError):
            parse_size("")
        with self.assertRaises(WindowSizeError):
            parse_size(None)

    def test_wrong_parts(self):
        with self.assertRaises(WindowSizeError):
            parse_size("500")
        with self.assertRaises(WindowSizeError):
            parse_size("500 400 300")

    def test_not_numbers(self):
        with self.assertRaises(WindowSizeError):
            parse_size("abc def")

    def test_out_of_range(self):
        with self.assertRaises(WindowSizeError):
            parse_size("100 400")
        with self.assertRaises(WindowSizeError):
            parse_size("500 50")


class TestValidateSize(unittest.TestCase):
    """Проверка границ."""

    def test_defaults(self):
        validate_size(DEFAULT_WIDTH, DEFAULT_HEIGHT)

    def test_invalid(self):
        with self.assertRaises(WindowSizeError):
            validate_size(10, 400)


if __name__ == "__main__":
    unittest.main()