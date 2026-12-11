import unittest
from .solution import is_rotation


class BasicTest(unittest.TestCase):
    def test_empty(self):
        self.assertTrue(is_rotation('',''))
        self.assertFalse(is_rotation('a',''))
        self.assertFalse(is_rotation('','a'))

    def test_is_rotation(self):
        self.assertTrue(is_rotation("erbottlewat", "waterbottle"))
        self.assertTrue(is_rotation("abc", "bca"))
        self.assertTrue(is_rotation("abc", "abc"))
        self.assertTrue(is_rotation("aabbaaabbbb", "bbbaabbaaab"))
        self.assertTrue(is_rotation("a", "a"))

    def test_is_not_substring(self):
        self.assertFalse(is_rotation('abcbvvvd','vvabvdcb'))
        self.assertFalse(is_rotation('abc','abcd'))
        self.assertFalse(is_rotation('a','b'))