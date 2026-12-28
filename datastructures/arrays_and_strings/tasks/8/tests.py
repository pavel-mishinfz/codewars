import copy
import random
import unittest
from .solution import reset


class BasicTest(unittest.TestCase):
    def _make_matrix(self, n: int, m: int) -> list[list[int]]:
        return [[random.randint(1, n*m) for _ in range(m)] for _ in range(n)]

    def test_empty(self):
        matrix = [[]]
        reset(matrix)
        self.assertListEqual(matrix, [[]])

    def test_one_item(self):
        init_matrix = self._make_matrix(1, 1)
        matrix = copy.deepcopy(init_matrix)

        reset(matrix)

        self.assertListEqual(matrix, init_matrix)

        matrix[0][0] = 0
        reset(matrix)

        self.assertListEqual(matrix, [[0]])

    def test_square_even(self):
        n = 10
        init_matrix = self._make_matrix(n, n)
        matrix = copy.deepcopy(init_matrix)

        reset(matrix)

        self.assertListEqual(matrix, init_matrix)

        cell_to_reset = ((0, 0), (3, 2), (5, 5))
        for r, c in cell_to_reset:
            matrix[r][c] = 0
        reset(matrix)

        for r, c in cell_to_reset:
            for i in range(n):
                init_matrix[r][i] = 0
                init_matrix[i][c] = 0
        self.assertListEqual(matrix, init_matrix)

    def test_square_odd(self):
        n = 7
        init_matrix = self._make_matrix(n, n)
        matrix = copy.deepcopy(init_matrix)

        reset(matrix)

        self.assertListEqual(matrix, init_matrix)

        cell_to_reset = ((1, 4), (6, 6))
        for r, c in cell_to_reset:
            matrix[r][c] = 0
        reset(matrix)

        for r, c in cell_to_reset:
            for i in range(n):
                init_matrix[r][i] = 0
                init_matrix[i][c] = 0
        self.assertListEqual(matrix, init_matrix)

    def test_rectangle(self):
        n = 13
        m = 7
        init_matrix = self._make_matrix(n, m)
        matrix = copy.deepcopy(init_matrix)

        reset(matrix)

        self.assertListEqual(matrix, init_matrix)

        cell_to_reset = ((0, 0), (3, 2), (5, 5), (9, 4))
        for r, c in cell_to_reset:
            matrix[r][c] = 0
        reset(matrix)

        for r, c in cell_to_reset:
            for i in range(n):
                init_matrix[i][c] = 0
            for j in range(m):
                init_matrix[r][j] = 0
        self.assertListEqual(matrix, init_matrix)
