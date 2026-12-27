class Node:
    def __init__(self, val: int) -> None:
        self.prev: Node | None = None
        self.next: Node | None = None
        self.value = val


class DoubleLinkedList:
    def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0

    def size(self):
        return self._size

    def append_to_tail(self, val: int) -> None:
        n = Node(val)
        if self.head is None:
            self.head = n
        else:
            n.prev = self.tail
            self.tail.next = n
        self.tail = n
        self._size += 1

    def find(self, val: int) -> Node | None:
        curr_node = self.head
        while curr_node is not None and curr_node.value != val:
            curr_node = curr_node.next
        return curr_node

    def get_values_forward(self) -> list[int]:
        values = []
        curr_node = self.head
        while curr_node is not None:
            values.append(curr_node.value)
            curr_node = curr_node.next
        return values

    def get_values_backward(self) -> list[int]:
        values = []
        curr_node = self.tail
        while curr_node is not None:
            values.append(curr_node.value)
            curr_node = curr_node.prev
        return values

    def insert(self, before_node: Node, val: int) -> None:
        target_node = self._find_node(before_node)

        new_node = Node(val)
        if target_node is self.head:
            self.head = new_node
        else:
            target_node.prev.next = new_node
            new_node.prev = target_node.prev
        target_node.prev = new_node
        new_node.next = target_node
        self._size += 1

    def delete(self, delete_node: Node) -> None:
        target_node = self._find_node(delete_node)

        prev_node = target_node.prev
        next_node = target_node.next

        if prev_node is None and next_node is None:
            self.head = None
            self.tail = None
        elif prev_node is None:
            self.head = next_node
            self.head.prev = prev_node
        elif next_node is None:
            self.tail = prev_node
            self.tail.next = next_node
        else:
            prev_node.next = next_node
            next_node.prev = prev_node

        self._size -= 1

    def _find_node(self, target_node: Node) -> Node | None:
        curr_node = self.head
        while curr_node is not None and curr_node is not target_node:
            curr_node = curr_node.next

        if curr_node is None:
            raise ValueError('Node not found')

        return curr_node