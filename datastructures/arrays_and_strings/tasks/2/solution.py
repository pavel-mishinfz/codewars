"""
Для двух строк напишите метод, определяющий, является ли одна строка
перестановкой другой.
"""
from collections import Counter


def is_permutation(s1: str, s2: str) -> bool:
    """Time: O(N). Auxiliary space: O(N)."""
    if len(s1) != len(s2):
        return False

    counter_s1 = Counter(s1)
    counter_s2 = Counter(s2)
    for ch, count in counter_s2.items():
        if counter_s1.get(ch, 0) != count:
            return False
    return True
