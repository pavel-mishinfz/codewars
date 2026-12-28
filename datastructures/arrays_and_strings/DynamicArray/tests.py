import unittest
from .dynamic_array import DynamicArray


class TestDynamicArray(unittest.TestCase):
    def setUp(self):
        self.da = DynamicArray()

    def tearDown(self):
        pass

    def test_init(self):
        self.assertEqual(self.da.size(), 0)
        self.assertEqual(self.da.capacity(), 16)

    def test_append_item(self):
        for i in range(16):
            self.da.append(i)
        self.assertEqual(self.da.size(), 16)

        self.da.append(100)
        self.assertEqual(self.da.size(), 17)
        self.assertEqual(self.da.capacity(), 32)

    def test_get_item(self):
        for i in range(6):
            self.da.append(i)

        self.assertEqual(self.da[0], 0)
        self.assertEqual(self.da[2], 2)

        self.assertRaises(IndexError, self.da.__getitem__, -1)
        self.assertRaises(IndexError, self.da.__getitem__, 12)
        self.assertRaises(IndexError, self.da.__getitem__, 99999)

    def test_set_item(self):
        for i in range(6):
            self.da.append(i)
        self.da[0] = -100
        self.da[5] = 100

        self.assertEqual(self.da[0], -100)
        self.assertEqual(self.da[5], 100)

        self.assertRaises(IndexError, self.da.__setitem__, -1, 1313)
        self.assertRaises(IndexError, self.da.__setitem__, 12, 1313)
        self.assertRaises(IndexError, self.da.__setitem__, 99999, 1313)

    def test_insert_item(self):
        for i in range(4):
            self.da.append(i)
        self.da.insert(0, 999)

        self.assertEqual(self.da.size(), 5)
        self.assertEqual(self.da.capacity(), 16)
        self.assertEqual(self.da[0], 999)
        self.assertEqual(self.da[1], 0)
        self.assertEqual(self.da[4], 3)

        self.da.insert(self.da.size(), 1313)

        self.assertEqual(self.da.size(), 6)
        self.assertEqual(self.da.capacity(), 16)
        self.assertEqual(self.da[4], 3)
        self.assertEqual(self.da[5], 1313)

        for i in range(5, 15):
            self.da.append(i)
        self.da.insert(12, -789)

        self.assertEqual(self.da.size(), 17)
        self.assertEqual(self.da.capacity(), 32)
        self.assertEqual(self.da[11], 10)
        self.assertEqual(self.da[12], -789)
        self.assertEqual(self.da[13], 11)

        self.assertRaises(IndexError, self.da.insert, -1, 555)
        self.assertRaises(IndexError, self.da.insert, 25, 555)
        self.assertRaises(IndexError, self.da.insert, 99999, 555)

    def test_delete_item_by_index(self):
        for i in range(32):
            self.da.append(i)

        self.da.delete(0)
        self.da.delete(5)
        self.da.delete(29)

        self.assertEqual(self.da.size(), 29)
        self.assertEqual(self.da.capacity(), 32)
        self.assertListEqual(
            self.da.get_array(),
            [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
        )

        for _ in range(10, 30):
            self.da.delete(9)

        self.assertEqual(self.da.size(), 9)
        self.assertEqual(self.da.capacity(), 16)
        self.assertListEqual(
            self.da.get_array(),
            [1, 2, 3, 4, 5, 7, 8, 9, 10]
        )

        self.assertRaises(IndexError, self.da.delete, -1)
        self.assertRaises(IndexError, self.da.delete, 22)
        self.assertRaises(IndexError, self.da.delete, 99999)
