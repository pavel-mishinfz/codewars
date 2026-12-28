"""
Имеется изображение, представленное матрицей N×N; каждый пиксел представлен 4 байтами.
Напишите метод для поворота изображения на 90 градусов.
Удастся ли вам выполнить эту операцию «на месте»?
"""


def rotate(matrix: list[list[int]]) -> None:
    """Time: O(N^2). Auxiliary space: O(1)."""
    n = len(matrix)
    for i in range(n//2):
        for j in range(i, n-i-1):
            matrix[i][j], matrix[j][n-i-1] = matrix[j][n-i-1], matrix[i][j]
            matrix[i][j], matrix[n-j-1][i] = matrix[n-j-1][i], matrix[i][j]
            matrix[n-j-1][i], matrix[n-i-1][n-j-1] = matrix[n-i-1][n-j-1], matrix[n-j-1][i]
