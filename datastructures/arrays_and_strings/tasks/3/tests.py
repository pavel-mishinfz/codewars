import unittest
from .solution import replace_spaces


class BasicTest(unittest.TestCase):
    def _assert_replacement(
        self, s: str, length: int, expected: str
    ) -> None:
        chars = list(s)
        replace_spaces(chars, length)
        self.assertEqual(chars, list(expected))

    def test_empty_string(self):
        self._assert_replacement('', 0, '')

    def test_without_spaces(self):
        self._assert_replacement('a', 1, 'a')
        self._assert_replacement('hello', 5, 'hello')

    def test_single_space(self):
        self._assert_replacement('   ', 1, '%20')

    def test_between_words(self):
        self._assert_replacement(
            'Mr John Smith    ', 13,
            'Mr%20John%20Smith'
        )

    def test_consecutive_spaces(self):
        self._assert_replacement(
            'a  b    ', 4,
            'a%20%20b'
        )

    def test_leading_space(self):
        self._assert_replacement(
            ' hello  ', 6,
            '%20hello'
        )

    def test_trailing_space(self):
        self._assert_replacement(
            'hello   ', 6,
            'hello%20'
        )

    def test_only_spaces(self):
        self._assert_replacement(
            '         ', 3,
            '%20%20%20'
        )

    def test_combined(self):
        self._assert_replacement(
            ' hello   World    !                ', 19,
            '%20hello%20%20%20World%20%20%20%20!'
        )