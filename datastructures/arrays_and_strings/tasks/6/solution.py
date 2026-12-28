"""
Реализуйте метод для выполнения простейшего сжатия строк с использова-
нием счетчика повторяющихся символов. Например, строка aabcccccaaa пре-
вращается в a2b1c5a3. Если «сжатая» строка не становится короче исходной,
то метод возвращает исходную строку. Предполагается, что строка состоит
только из букв верхнего и нижнего регистра (a—z).
"""

def compress(s: str) -> str:
    """Time: O(N). Auxiliary space: O(N)."""
    compressed_parts = []
    i = 0
    while i < len(s):
        j = i + 1
        cnt = 1
        while j < len(s) and s[i] == s[j]:
            cnt += 1
            j += 1
        compressed_parts.append(f'{s[i]}{cnt}')
        i = j
    result = ''.join(compressed_parts)
    return s if len(result) >= len(s) else result
