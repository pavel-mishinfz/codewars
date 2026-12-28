import copy
import unittest
from .solution import rotate


class BasicTest(unittest.TestCase):
    def setUp(self):
        n = 100
        self.matrix = [[j+1 for j in range(i*n, (i+1)*n)] for i in range(n)]

    def _print_matrix(self, matrix: list[list[int]]):
        for row in matrix:
            print(row)
        print('\n')

    def test_rotate_90(self):
        init_matrix = copy.deepcopy(self.matrix)
        self._print_matrix(init_matrix)

        rotate(self.matrix)
        self._print_matrix(self.matrix)

        self.assertEqual(len(self.matrix), len(init_matrix))
        self.assertEqual(len(self.matrix[0]), len(init_matrix[0]))
        for i in range(len(self.matrix)):
            self.assertListEqual(self.matrix[i][::], [row[i] for row in init_matrix][::-1])
