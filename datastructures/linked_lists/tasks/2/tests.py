import unittest
from .solution import find_kth_from_end, LinkedList


class BasicTest(unittest.TestCase):
    def test_find_head(self):
        llist = LinkedList()

        for i in range(7):
            llist.append_to_tail(i)

        self.assertEqual(find_kth_from_end(llist, 7).value, 0)

    def test_find_tail(self):
        llist = LinkedList()

        for i in range(7):
            llist.append_to_tail(i)

        self.assertEqual(find_kth_from_end(llist, 1).value, 6)

    def test_find_middle(self):
        llist = LinkedList()

        for i in range(7):
            llist.append_to_tail(i)

        self.assertEqual(find_kth_from_end(llist, 3).value, 4)