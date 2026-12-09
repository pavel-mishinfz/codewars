import unittest
from .solution import compress


class BasicTest(unittest.TestCase):
    def test_uncompress(self):
        self.assertEqual(compress(''), '')
        self.assertEqual(compress('a'), 'a')
        self.assertEqual(compress('abcdef'), 'abcdef')
        self.assertEqual(compress('abcdefabcdef'), 'abcdefabcdef')
        self.assertEqual(compress('abbbacd'), 'abbbacd')
        self.assertEqual(compress('aAAabcdCg'), 'aAAabcdCg')

    def test_compress(self):
        self.assertEqual(compress('a'*1024), 'a1024')
        self.assertEqual(compress('qqwwweeccvvbbbbb'), 'q2w3e2c2v2b5')
        self.assertEqual(compress('aabcccccaaa'), 'a2b1c5a3')
