"""
Реализуйте алгоритм, определяющий, все ли символы в строке встречаются
только один раз. А если при этом запрещено использование дополнительных
структур данных?
"""

def all_unique(s: str) -> bool:
    """Time: O(N). Auxiliary space: O(N)."""
    ht = {}
    for ch in s:
        if ht.get(ch) is not None:
            return False
        ht[ch] = True
    return True

    # """Time: O(N * log N). Auxiliary space: O(N)."""
    # sorted_s = sorted(s)
    # prev_ch = None
    # for curr_ch in sorted_s:
    #     if prev_ch == curr_ch:
    #         return False
    #     prev_ch = curr_ch
    # return True