import unittest
from .solution import all_unique


class BasicTest(unittest.TestCase):
    def test_only_unique(self):
        self.assertTrue(all_unique('qwertyu'))

    def test_without_unique(self):
        self.assertFalse(all_unique('qqwwweeccvvbbbbb'))

    def test_upper_case(self):
        self.assertTrue(all_unique('qweRtyuABCm'))
        self.assertFalse(all_unique('qwertyuABCC'))

    def test_spec_symbols(self):
        self.assertTrue(all_unique('#$%^&*('))
        self.assertTrue(all_unique('$%^qweRtyu&(ABCm'))
        self.assertFalse(all_unique('!@#$%@#'))
