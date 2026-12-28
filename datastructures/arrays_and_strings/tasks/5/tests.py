import unittest
from .solution import is_similar_words


class BasicTest(unittest.TestCase):
    def test_empty(self):
        self.assertTrue(is_similar_words('', ''))

    def test_without_modification(self):
        self.assertTrue(is_similar_words('1234', '1234'))
        self.assertTrue(is_similar_words('sssss', 'sssss'))

    def test_add_chars(self):
        self.assertTrue(is_similar_words('abcd', 'zabcd'))
        self.assertTrue(is_similar_words('hell', 'hello'))
        self.assertTrue(is_similar_words('zxcvbn', 'zxJcvbn'))
        self.assertTrue(is_similar_words('zxcvbn', 'zxcv bn'))

        self.assertFalse(is_similar_words('abcd', 'ghjkhabcd'))
        self.assertFalse(is_similar_words('hell', 'hellowoRld'))
        self.assertFalse(is_similar_words('zxcvbn', 'zxJtyiodcvbn'))
        self.assertFalse(is_similar_words('zxcvbn', ' zxcvbn  '))

    def test_replace_chars(self):
        self.assertTrue(is_similar_words('abcd', 'Lbcd'))
        self.assertTrue(is_similar_words('hell', 'help'))
        self.assertTrue(is_similar_words('zxcvbn', 'zxc_bn'))
        self.assertTrue(is_similar_words('zxcvbn', 'z cvbn'))

        self.assertFalse(is_similar_words('abcd', 'ABCD'))
        self.assertFalse(is_similar_words('aaab', 'abbb'))
        self.assertFalse(is_similar_words('hell', 'kill'))
        self.assertFalse(is_similar_words('zxcvbn', 'z    n'))

    def test_delete_chars(self):
        self.assertTrue(is_similar_words('abcd', 'bcd'))
        self.assertTrue(is_similar_words('hello', 'hell'))
        self.assertTrue(is_similar_words('zxcvbn', 'zxcbn'))

        self.assertFalse(is_similar_words('abcd', ''))
        self.assertFalse(is_similar_words('hell', 'll'))
        self.assertFalse(is_similar_words('zxcvbn', 'zn'))

    def test_combined(self):
        self.assertFalse(is_similar_words('abcd', 'efghz'))
        self.assertFalse(is_similar_words('abcd', 'efg'))

