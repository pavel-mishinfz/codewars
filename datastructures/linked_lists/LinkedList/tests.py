import unittest
from .linked_list import LinkedList, Node


class TestLinkedList(unittest.TestCase):
    def test_init(self):
        llist = LinkedList()

        self.assertEqual(llist.size(), 0)
        self.assertIsNone(llist.head)
        self.assertIsNone(llist.tail)

    def test_append_to_tail(self):
        llist = LinkedList()

        for i in range(1, 4):
            llist.append_to_tail(i)

        self.assertEqual(llist.size(), 3)
        self.assertEqual(llist.head.value, 1)
        self.assertEqual(llist.tail.value, 3)
        self.assertEqual(llist.head.next.next, llist.tail)

    def test_find(self):
        llist = LinkedList()

        for i in range(16):
            llist.append_to_tail(i)

        n = llist.find(0)
        self.assertEqual(n, llist.head)
        self.assertEqual(n.value, 0)

        n = llist.find(7)
        self.assertEqual(n.value, 7)
        self.assertEqual(n.next.value, 8)

        n = llist.find(15)
        self.assertEqual(n.value, 15)
        self.assertIsNone(n.next)

        llist.append_to_tail(15)
        llist.append_to_tail(15)
        llist.append_to_tail(15)

        n = llist.find(15)
        self.assertEqual(n.value, 15)
        self.assertEqual(n.next.value, 15)

        n = llist.find(34234)
        self.assertIsNone(n)

    def test_find_all(self):
        llist = LinkedList()

        for i in range(8):
            llist.append_to_tail(i)
            llist.append_to_tail(997)

        items = llist.find_all(997)
        self.assertEqual([item.value for item in items], [997]*8)
        self.assertEqual(items[0], llist.head.next)
        self.assertEqual(items[-1], llist.tail)
        self.assertEqual(llist.find_all(1001), [])

    def test_print(self):
        llist = LinkedList()

        for i in range(8):
            llist.append_to_tail(i)

        self.assertListEqual(llist.get_values(), [0, 1, 2, 3, 4, 5, 6, 7])

    def test_insert(self):
        llist = LinkedList()

        for i in range(16):
            llist.append_to_tail(i)

        llist.insert(llist.head, -113)
        self.assertEqual(llist.size(), 17)
        self.assertEqual(llist.head.value, -113)
        self.assertEqual(llist.head.next.value, 0)
        self.assertEqual(llist.get_values(), [-113, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15])

        llist.insert(llist.find(7), 1001)
        self.assertEqual(llist.size(), 18)
        self.assertEqual(llist.find(6).next.value, 1001)
        self.assertEqual(llist.get_values(), [-113, 0, 1, 2, 3, 4, 5, 6, 1001, 7, 8, 9, 10, 11, 12, 13, 14, 15])

        llist.insert(llist.tail, 1241)
        self.assertEqual(llist.size(), 19)
        self.assertEqual(llist.find(1241).next, llist.tail)
        self.assertEqual(llist.get_values(), [-113, 0, 1, 2, 3, 4, 5, 6, 1001, 7, 8, 9, 10, 11, 12, 13, 14, 1241, 15])

        self.assertRaises(ValueError, llist.insert, Node(9862), 55)

    def test_delete(self):
        llist = LinkedList()

        llist.append_to_tail(777)
        llist.delete(llist.find(777))
        self.assertEqual(llist.size(), 0)
        self.assertEqual(llist.head, llist.tail)

        for i in range(16):
            llist.append_to_tail(i)

        llist.delete(llist.find(0))
        llist.delete(llist.find(15))
        llist.delete(llist.find(7))

        self.assertEqual(llist.size(), 13)
        self.assertEqual(llist.head.value, 1)
        self.assertEqual(llist.tail.value, 14)
        self.assertEqual(llist.find(6).next, llist.find(8))
        self.assertEqual(llist.get_values(), [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14])
        self.assertIsNone(llist.find(7))

        self.assertRaises(ValueError, llist.delete, Node(-1313))
