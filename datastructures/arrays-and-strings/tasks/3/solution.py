"""
Напишите метод, заменяющий все пробелы в строке символами '%20'. Можете
считать, что длина строки позволяет сохранить дополнительные символы,
а фактическая длина строки известна заранее.
"""


def replace_spaces(chars: list[str], length: int) -> None:
    """Time: O(N). Auxiliary space: O(1)."""
    space_count = 0
    for i in range(length):
        if chars[i] == ' ':
            space_count += 1

    new_length = length + space_count * 2
    i = length - 1
    while i >= 0:
        if chars[i] == ' ':
            chars[new_length-1] = '0'
            chars[new_length-2] = '2'
            chars[new_length-3] = '%'
            new_length -= 3
        else:
            chars[new_length-1] = chars[i]
            new_length -= 1
        i -= 1
