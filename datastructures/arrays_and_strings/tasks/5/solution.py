"""
Существуют три вида модифицирующих операций со строками: вставка
символа, удаление символа и замена символа. Напишите функцию, которая
проверяет, находятся ли две строки на расстоянии одной модификации (или
нуля модификаций).
"""


def is_similar_words(s1: str, s2: str) -> bool:
    """Time: O(N). Auxiliary space: O(1)."""
    if abs(len(s1) - len(s2)) > 1:
        return False

    cnt_changes = 0
    if len(s1) == len(s2):
        for i in range(len(s1)):
            if s1[i] != s2[i]:
                cnt_changes += 1
    else:
        if len(s1) > len(s2):
            s1, s2 = s2, s1
        i = j = 0
        while i < len(s1) and j < len(s2):
            if s1[i] == s2[j]:
                i += 1
                j += 1
                continue
            cnt_changes += 1
            j += 1
    return True if cnt_changes < 2 else False
