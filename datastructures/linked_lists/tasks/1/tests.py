import unittest
from .solution import remove_duplicates, LinkedList


class BasicTest(unittest.TestCase):
    def test_no_duplicates(self):
        llist = LinkedList()

        llist.append_to_tail(0)

        remove_duplicates(llist)
        self.assertListEqual(llist.get_values(), [0])

        for i in range(1, 7):
            llist.append_to_tail(i)

        remove_duplicates(llist)
        self.assertListEqual(llist.get_values(), list(range(7)))

    def test_duplicate_in_head(self):
        llist = LinkedList()

        for i in range(7):
            llist.append_to_tail(i)

        llist.insert(llist.head, 0)

        remove_duplicates(llist)
        self.assertListEqual(llist.get_values(), list(range(7)))

    def test_duplicate_in_middle(self):
        llist = LinkedList()

        for i in range(7):
            llist.append_to_tail(i)

        llist.insert(llist.find(4), 4)

        remove_duplicates(llist)
        self.assertListEqual(llist.get_values(), list(range(7)))

    def test_duplicate_in_tail(self):
        llist = LinkedList()

        for i in range(7):
            llist.append_to_tail(i)

        llist.append_to_tail(6)

        remove_duplicates(llist)
        self.assertListEqual(llist.get_values(), list(range(7)))

    def test_only_duplicates(self):
        llist = LinkedList()

        llist.append_to_tail(-1311)
        llist.append_to_tail(-1311)

        remove_duplicates(llist)
        self.assertListEqual(llist.get_values(), [-1311])

        llist = LinkedList()

        for _ in range(7):
            llist.append_to_tail(7)

        remove_duplicates(llist)
        self.assertListEqual(llist.get_values(), [7])

    def test_random_duplicates(self):
        import random

        llist = LinkedList()

        unique_values = set()
        vals = [random.randint(-20, 20) for _ in range(100)]
        for val in vals:
            llist.append_to_tail(val)
            unique_values.add(val)

        remove_duplicates(llist)
        self.assertListEqual(sorted(llist.get_values()), sorted(list(unique_values)))
