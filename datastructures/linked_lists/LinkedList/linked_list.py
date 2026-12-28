class Node:
    def __init__(self, val: int):
        self.value: int = val
        self.next: Node | None = None


class LinkedList:
    def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size: int = 0

    def size(self) -> int:
        return self._size

    def append_to_tail(self, val: int) -> None:
        n = Node(val)
        if self.tail is None:
            self.head = n
        else:
            self.tail.next = n
        self.tail = n
        self._size += 1

    def find(self, val: int) -> Node | None:
        n = self.head
        while n is not None and n.value != val:
            n = n.next
        return n

    def find_all(self, val: int) -> list[Node]:
        n = self.head
        items = []
        while n is not None:
            if n.value == val:
                items.append(n)
            n = n.next
        return items

    def insert(self, before_node: Node, val: int) -> None:
        prev_node = None
        curr_node = self.head
        while curr_node is not None and curr_node is not before_node:
            prev_node = curr_node
            curr_node = curr_node.next

        if curr_node is None:
            raise ValueError('Node not found')

        new_node = Node(val)
        new_node.next = curr_node

        if curr_node is self.head:
            self.head = new_node
        else:
            prev_node.next = new_node
        self._size += 1

    def delete(self, delete_node: Node) -> None:
        prev_node = None
        curr_node = self.head
        while curr_node is not None and curr_node is not delete_node:
            prev_node = curr_node
            curr_node = curr_node.next

        if curr_node is None:
            raise ValueError('Node not found')

        if curr_node is self.head:
            self.head = self.head.next
        else:
            prev_node.next = curr_node.next

        if curr_node is self.tail:
            self.tail = prev_node

        self._size -= 1

    def get_values(self) -> list[int]:
        values = []
        n = self.head
        while n is not None:
            values.append(n.value)
            n = n.next
        return values
