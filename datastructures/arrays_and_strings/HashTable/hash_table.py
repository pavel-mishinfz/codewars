from typing import Callable


class HashTable:
    def __init__(self, size: int, step: int):
        self.size = size
        self.step = step
        self.storage = [None] * self.size

    def add(self, key: str, value: int) -> int | None:
        slot = self.find(key)
        if slot is None:
            slot = self.seek_slot(key)
        if slot is None:
            return None
        self.storage[slot] = (key, value)
        return slot

    def find(self, key: str) -> int | None:
        return self._find_slot(
            key, lambda slot, k: self.storage[slot] is not None and self.storage[slot][0] == k
        )

    def delete(self, key: str) -> int | None:
        slot = self.find(key)
        if slot is None:
            return None
        self.storage[slot] = None
        return slot

    def seek_slot(self, key: str) -> int | None:
        return self._find_slot(key, lambda slot, _: self.storage[slot] is None)

    def _find_slot(self, key: str, predicate: Callable[[int, str], bool]) -> int | None:
        hash_code = self._get_hash_code(key)
        slot = next_slot = hash_code % self.size
        while not predicate(next_slot, key):
            next_slot = (next_slot + self.step) % self.size
            if next_slot == slot:
                return None
        return next_slot

    def _get_hash_code(self, key: str) -> int:
        return sum(ord(ch) for ch in key) % (2**32 - 1)
