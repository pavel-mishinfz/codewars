"""
Напишите алгоритм, реализующий следующее условие: если элемент матрицы
M×N равен 0, то весь столбец и вся строка обнуляются.
"""


def reset(matrix: list[list[int]]) -> None:
    """Time: O(N^2). Auxiliary space: O(N)."""
    n = len(matrix)
    m = len(matrix[0])
    cell_to_reset = []
    for i in range(n):
        for j in range(m):
            if matrix[i][j] == 0:
                cell_to_reset.append((i, j))

    for r, c in cell_to_reset:
        for i in range(n):
            matrix[i][c] = 0

        for j in range(m):
            matrix[r][j] = 0
