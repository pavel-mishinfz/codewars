"""
Напишите функцию, которая проверяет, является ли заданная строка перестановкой палиндрома.
Палиндром не ограничивается словами из словаря.
"""


def is_palindrome_permutation(s: str) -> bool:
    """Time: O(N). Auxiliary space: O(N)."""
    counter = {}
    for ch in s.lower():
        if ch == ' ':
            continue
        counter[ch] = counter.get(ch, 0) + 1

    count_odd_chars = 0
    for ch in counter:
        if counter[ch] % 2 != 0:
            count_odd_chars += 1

    return True if count_odd_chars < 2 else False