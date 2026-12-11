"""
Допустим, что существует метод isSubstring, проверяющий, является ли
одно слово подстрокой другого. Для двух строк s1 и s2 напишите код, кото-
рый проверяет, получена ли строка s2 циклическим сдвигом s1, используя
только один вызов метода isSubstring (пример: слово waterbottle получено
циклическим сдвигом erbottlewat).
"""


def is_rotation(s1: str, s2: str) -> bool:
    """Time: O(N). Auxiliary space: O(1)."""
    if len(s1) != len(s2):
        return False

    if s2 in s1+s1: # call isSubstring()
        return True
    return False
