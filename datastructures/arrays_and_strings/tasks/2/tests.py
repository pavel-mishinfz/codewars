import unittest
from .solution import is_permutation


class BasicTest(unittest.TestCase):
    def test_empty(self):
        self.assertTrue(is_permutation('', ''))
        self.assertFalse(is_permutation('qwer', ''))
        self.assertFalse(is_permutation('', 'asdf'))

    def test_is_permutation(self):
        self.assertTrue(is_permutation('jjjj', 'jjjj'))
        self.assertTrue(is_permutation('dfggghaads', 'dfggghaads'))
        self.assertTrue(is_permutation('dfggghaads', 'sdaahgggfd'))
        self.assertTrue(is_permutation('dfggghaads', 'gggfdsdaah'))
        self.assertTrue(is_permutation('Dfg#gHa$aKKs', '#g$HaDfgaKsK'))
        self.assertTrue(is_permutation('a ab abc d de def', 'a d def abc de ab'))

    def test_is_not_permutation(self):
        self.assertFalse(is_permutation('qwer', 'qwert'))
        self.assertFalse(is_permutation('qwert', 'qwer'))
        self.assertFalse(is_permutation('aaaaa', 'bbbbb'))
        self.assertFalse(is_permutation('aaaab', 'aaaaa'))
        self.assertFalse(is_permutation('zxBcvN', 'nzxcvb'))
        self.assertFalse(is_permutation('fghj', 'fghj '))
