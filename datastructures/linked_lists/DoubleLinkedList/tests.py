import unittest
from .double_linked_list import DoubleLinkedList, Node


class DoubleLinkedListTest(unittest.TestCase):
    def test_init(self):
        dllist = DoubleLinkedList()

        self.assertEqual(dllist.size(), 0)
        self.assertIsNone(dllist.head)
        self.assertIsNone(dllist.tail)

    def test_append_to_tail(self):
        dllist = DoubleLinkedList()

        for i in range(1, 4):
            dllist.append_to_tail(i)

        self.assertEqual(dllist.size(), 3)
        self.assertEqual(dllist.head.value, 1)
        self.assertEqual(dllist.tail.value, 3)
        self.assertEqual(dllist.head.next.next, dllist.tail)
        self.assertEqual(dllist.tail.prev.prev, dllist.head)

    def test_find(self):
        dllist = DoubleLinkedList()

        for i in range(16):
            dllist.append_to_tail(i)

        n = dllist.find(0)
        self.assertEqual(n, dllist.head)
        self.assertEqual(n.value, 0)

        n = dllist.find(7)
        self.assertEqual(n.value, 7)
        self.assertEqual(n.next.value, 8)

        n = dllist.find(15)
        self.assertEqual(n.value, 15)
        self.assertIsNone(n.next)

        dllist.append_to_tail(15)
        dllist.append_to_tail(15)
        dllist.append_to_tail(15)

        n = dllist.find(15)
        self.assertEqual(n.value, 15)
        self.assertEqual(n.next.value, 15)

        n = dllist.find(34234)
        self.assertIsNone(n)

    def test_print(self):
        dllist = DoubleLinkedList()

        for i in range(8):
            dllist.append_to_tail(i)

        self.assertListEqual(dllist.get_values_forward(), [0, 1, 2, 3, 4, 5, 6, 7])
        self.assertListEqual(dllist.get_values_backward(), [0, 1, 2, 3, 4, 5, 6, 7][::-1])

    def test_insert(self):
        dllist = DoubleLinkedList()

        for i in range(16):
            dllist.append_to_tail(i)

        dllist.insert(dllist.head, -113)
        self.assertEqual(dllist.size(), 17)
        self.assertEqual(dllist.find(-113), dllist.head)
        self.assertEqual(dllist.find(-113).next, dllist.find(0))
        self.assertEqual(dllist.find(0).prev, dllist.head)
        self.assertEqual(dllist.find(0).next, dllist.find(1))

        dllist.insert(dllist.find(7), 1001)
        self.assertEqual(dllist.size(), 18)
        self.assertEqual(dllist.find(1001).next, dllist.find(7))
        self.assertEqual(dllist.find(1001).prev, dllist.find(6))

        dllist.insert(dllist.tail, 1241)
        self.assertEqual(dllist.size(), 19)
        self.assertEqual(dllist.find(1241).next, dllist.tail)
        self.assertEqual(dllist.tail.prev, dllist.find(1241))

        self.assertListEqual(
            dllist.get_values_forward(),
            [-113, 0, 1, 2, 3, 4, 5, 6, 1001, 7, 8, 9, 10, 11, 12, 13, 14, 1241, 15]
        )
        self.assertListEqual(
            dllist.get_values_backward(),
            [-113, 0, 1, 2, 3, 4, 5, 6, 1001, 7, 8, 9, 10, 11, 12, 13, 14, 1241, 15][::-1]
        )

        self.assertRaises(ValueError, dllist.insert, Node(9862), 55)

    def test_delete(self):
        dllist = DoubleLinkedList()

        dllist.append_to_tail(777)
        dllist.delete(dllist.find(777))
        self.assertEqual(dllist.size(), 0)
        self.assertEqual(dllist.head, dllist.tail)

        for i in range(16):
            dllist.append_to_tail(i)

        dllist.delete(dllist.find(0))
        dllist.delete(dllist.find(15))
        dllist.delete(dllist.find(7))

        self.assertEqual(dllist.size(), 13)
        self.assertEqual(dllist.head, dllist.find(1))
        self.assertEqual(dllist.tail, dllist.find(14))
        self.assertEqual(dllist.find(6).next, dllist.find(8))
        self.assertEqual(dllist.get_values_forward(), [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14])
        self.assertEqual(dllist.get_values_backward(), [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14][::-1])

        self.assertIsNone(dllist.find(7))

        self.assertRaises(ValueError, dllist.delete, Node(-1313))
