import unittest
from .solution import is_palindrome_permutation


class BasicTest(unittest.TestCase):
    def test_empty(self):
        self.assertTrue(is_palindrome_permutation(''))
        self.assertTrue(is_palindrome_permutation('    '))

    def test_all_odd_chars(self):
        self.assertTrue(is_palindrome_permutation('a'))
        self.assertFalse(is_palindrome_permutation('ab'))
        self.assertFalse(is_palindrome_permutation('abababccdcdd'))
        self.assertFalse(is_palindrome_permutation('qwerty'))

    def test_all_even_chars(self):
        self.assertTrue(is_palindrome_permutation('aaaa'))
        self.assertTrue(is_palindrome_permutation('ababbbaa'))

    def test_odd_and_even_chars(self):
        self.assertTrue(is_palindrome_permutation('agcghahhc'))
        self.assertTrue(is_palindrome_permutation('abacbbbacad'))
        self.assertFalse(is_palindrome_permutation('aaabbbccgggg'))

    def test_with_spaces(self):
        self.assertTrue(is_palindrome_permutation('t act  co   a'))
        self.assertFalse(is_palindrome_permutation('ab ba cd'))

    def test_upper_and_lower_cases(self):
        self.assertTrue(is_palindrome_permutation('WorLd lord w'))
        self.assertFalse(is_palindrome_permutation('hello World'))
        self.assertFalse(is_palindrome_permutation('World Lord V'))
