class DynamicArray:
    def __init__(self):
        self._scale = 2
        self._count = 0
        self._capacity = 16
        self._storage: list[int | None] = [None] * self._capacity

    def size(self):
        return self._count

    def capacity(self):
        return self._capacity

    def append(self, value: int) -> None:
        if self._count == self._capacity:
            self._resize(new_capacity=self._capacity * self._scale)
        self._storage[self._count] = value
        self._count += 1

    def __getitem__(self, index: int) -> int:
        if index < 0 or index >= self._count:
            raise IndexError('Index out of range')
        return self._storage[index]

    def __setitem__(self, index: int, value: int) -> None:
        if index < 0 or index >= self._count:
            raise IndexError('Index out of range')
        self._storage[index] = value

    def insert(self, index: int, value: int) -> None:
        if index < 0 or index > self._count:
            raise IndexError('Index out of range')

        if self._count == self._capacity:
            self._resize(new_capacity=self._capacity * self._scale)

        i = index
        curr_value = value
        while i <= self._count:
            prev_value = self._storage[i]
            self._storage[i] = curr_value
            curr_value = prev_value
            i +=  1
        self._count += 1

    def delete(self, index: int) -> None:
        if index < 0 or index >= self._count:
            raise IndexError('Index out of range')

        i = index
        while i < self._count - 1:
            self._storage[i] = self._storage[i+1]
            i += 1
        self._storage[i] = None
        self._count -= 1

        if self._count == self._capacity / self._scale:
            self._resize(new_capacity=self._capacity // self._scale)

    def get_array(self) -> list[int]:
        return self._storage[:self._count]

    def _resize(self, new_capacity: int) -> None:
        new_storage = [None] * new_capacity
        for i in range(self._count):
            new_storage[i] = self._storage[i]
        self._capacity = new_capacity
        self._storage = new_storage
