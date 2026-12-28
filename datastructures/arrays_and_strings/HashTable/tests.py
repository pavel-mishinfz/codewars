import unittest
from .hash_table import HashTable

class TestHashTable(unittest.TestCase):
    def setUp(self):
        self.ht = HashTable(size=7, step=3)
        self.items_to_add = [
            ('abc', 101),
            ('def', 301),
            ('opqr', 302),
            ('pqr', 401),
            ('ghi', 501),
            ('yzab', 502),
            ('stuv', 502),
        ]

    def test_add_item(self):
        indexes = set()
        for k, v in self.items_to_add:
            idx = self.ht.add(k, v)
            indexes.add(idx)

        self.assertEqual(len(indexes), self.ht.size)
        self.assertEqual(indexes, set(range(self.ht.size)))
        self.assertEqual(
            sorted([v for k, v in self.items_to_add]),
            sorted([v for k, v in self.ht.storage])
        )

    def test_add_item_without_free_slots(self):
        for k, v in self.items_to_add:
            self.ht.add(k, v)

        additional_items = [
            ('stu', 601),
            ('ghij', 602),
            ('jkl', 701),
            ('wxyz', 702),
        ]
        indexes = set()
        for k, v in additional_items:
            idx = self.ht.add(k, v)
            indexes.add(idx)

        self.assertEqual(len(indexes), 1)
        self.assertEqual(indexes, {None})
        self.assertListEqual(
            sorted([v for k, v in self.items_to_add]),
            sorted([v for k, v in self.ht.storage])
        )

    def test_update_item(self):
        for k, v in self.items_to_add:
            self.ht.add(k, v)

        new_values = []
        for k, v in self.items_to_add:
            new_value = v - 99999
            self.ht.add(k, new_value)
            new_values.append(new_value)

        self.assertListEqual(sorted(new_values), sorted([v for k, v in self.ht.storage]))

    def test_find_item(self):
        for k, v in self.items_to_add:
            self.ht.add(k, v)

        indexes = []
        for k, _ in self.items_to_add:
            idx = self.ht.find(k)
            indexes.append(idx)

        self.assertEqual(len(indexes), self.ht.size)
        self.assertEqual(set(indexes), set(range(self.ht.size)))
        self.assertListEqual(
            [item for item in self.items_to_add],
            [self.ht.storage[idx] for idx in indexes]
        )

    def test_find_not_exists_item(self):
        self.assertIsNone(self.ht.find('hello'))

    def test_delete_item(self):
        for k, v in self.items_to_add:
            self.ht.add(k, v)

        indexes = set()
        for k, _ in self.items_to_add:
            idx = self.ht.delete(k)
            indexes.add(idx)

        self.assertIsInstance(self.ht.add('I found free slot!', 1313), int)
        self.assertEqual(len(indexes), self.ht.size)
        self.assertEqual(indexes, set(range(self.ht.size)))

    def test_delete_not_exists_item(self):
        self.assertIsNone(self.ht.delete('world'))