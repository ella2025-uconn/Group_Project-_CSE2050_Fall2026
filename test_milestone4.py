import unittest
from product import Product
from algorithms import merge_sort, quick_sort, quick_select
from hash_mapping import HashMapping
from store import Store


class TestMergeSort(unittest.TestCase):

    def test_empty_and_single(self):
        empty = []
        merge_sort(empty)
        self.assertEqual(empty, [])

        p1 = Product("P100", "c", 10.55)
        single = [p1]
        merge_sort(single)
        self.assertEqual([p.get_id() for p in single], ["P100"])

    def test_reverse_order(self):
        p1 = Product("P100", "c", 10.55)
        p2 = Product("P200", "c", 16.55)
        p3 = Product("P300", "c", 20.55)
        p4 = Product("P400", "c", 18.55)
        p5 = Product("P500", "c", 30.55)
        products = [p5, p4, p3, p2, p1]
        merge_sort(products)
        expected = ["P100", "P200", "P300", "P400", "P500"]
        self.assertEqual([p.get_id() for p in products], expected)

    def test_duplicates(self):
        p1 = Product("P100", "c", 10.55)
        p2 = Product("P100", "c", 16.55)
        p3 = Product("P200", "c", 20.55)
        p4 = Product("P300", "c", 18.55)
        p5 = Product("P300", "c", 30.55)
        products = [p5, p4, p3, p2, p1]
        merge_sort(products)
        expected = ["P100", "P100", "P200", "P300", "P300"]
        self.assertEqual([p.get_id() for p in products], expected)

    def test_sorts_in_place_and_returns_none(self):
        p1 = Product("P100", "c", 10.55)
        p2 = Product("P200", "c", 16.55)
        products = [p2, p1]
        same_list = products
        self.assertIsNone(merge_sort(products))
        self.assertIs(products, same_list)
        self.assertEqual([p.get_id() for p in products], ["P100", "P200"])


class TestQuickSort(unittest.TestCase):

    def test_empty_and_single(self):
        empty = []
        quick_sort(empty)
        self.assertEqual(empty, [])

        p1 = Product("P100", "c", 10.55)
        single = [p1]
        quick_sort(single)
        self.assertEqual([p.get_id() for p in single], ["P100"])

    def test_reverse_order(self):
        p1 = Product("P100", "c", 10.55)
        p2 = Product("P200", "c", 16.55)
        p3 = Product("P300", "c", 20.55)
        p4 = Product("P400", "c", 18.55)
        p5 = Product("P500", "c", 30.55)
        products = [p5, p4, p3, p2, p1]
        quick_sort(products)
        expected = ["P100", "P200", "P300", "P400", "P500"]
        self.assertEqual([p.get_id() for p in products], expected)

    def test_duplicates(self):
        p1 = Product("P100", "c", 10.55)
        p2 = Product("P100", "c", 16.55)
        p3 = Product("P200", "c", 20.55)
        p4 = Product("P300", "c", 18.55)
        p5 = Product("P300", "c", 30.55)
        products = [p5, p4, p3, p2, p1]
        quick_sort(products)
        expected = ["P100", "P100", "P200", "P300", "P300"]
        self.assertEqual([p.get_id() for p in products], expected)

    def test_sorts_in_place_and_returns_none(self):
        p1 = Product("P100", "c", 10.55)
        p2 = Product("P200", "c", 16.55)
        products = [p2, p1]
        same_list = products
        self.assertIsNone(quick_sort(products))
        self.assertIs(products, same_list)
        self.assertEqual([p.get_id() for p in products], ["P100", "P200"])


class TestQuickSelect(unittest.TestCase):

    def test_first_rank(self):
        p1 = Product("P100", "c", 10.55)
        p2 = Product("P200", "c", 16.55)
        p3 = Product("P300", "c", 20.55)
        p4 = Product("P400", "c", 18.55)
        p5 = Product("P500", "c", 30.55)
        products = [p5, p4, p3, p2, p1]
        self.assertEqual(quick_select(products, 1).get_id(), "P100")

    def test_middle_rank(self):
        p1 = Product("P100", "c", 10.55)
        p2 = Product("P200", "c", 16.55)
        p3 = Product("P300", "c", 20.55)
        p4 = Product("P400", "c", 18.55)
        p5 = Product("P500", "c", 30.55)
        products = [p5, p4, p3, p2, p1]
        self.assertEqual(quick_select(products, 3).get_id(), "P300")

    def test_invalid_rank(self):
        p1 = Product("P100", "c", 10.55)
        p2 = Product("P200", "c", 16.55)
        p3 = Product("P300", "c", 20.55)
        products = [p3, p1, p2]
        self.assertIsNone(quick_select(products, 0))
        self.assertIsNone(quick_select(products, -1))
        self.assertIsNone(quick_select(products, 4))


class TestHashMapping(unittest.TestCase):

    def test_put_get_contains_len(self):
        mapping = HashMapping(size=3)
        mapping.put("P100", "Keyboard")
        mapping.put("P200", "Headphones")
        self.assertEqual(mapping.get("P100"), "Keyboard")
        self.assertEqual(mapping.get("P200"), "Headphones")
        self.assertTrue("P200" in mapping)
        self.assertFalse("P300" in mapping)
        self.assertEqual(len(mapping), 2)

    def test_update_existing_key(self):
        mapping = HashMapping(size=3)
        mapping.put("P100", "Keyboard")
        mapping.put("P100", "Wireless Keyboard")
        self.assertEqual(mapping.get("P100"), "Wireless Keyboard")
        self.assertEqual(len(mapping), 1)

    def test_missing_key_raises_key_error(self):
        mapping = HashMapping(size=3)
        mapping.put("P100", "Keyboard")
        with self.assertRaises(KeyError):
            mapping.get("P999")

    def test_empty_mapping(self):
        mapping = HashMapping()
        self.assertEqual(len(mapping), 0)
        self.assertFalse("P100" in mapping)
        with self.assertRaises(KeyError):
            mapping.get("P100")

    def test_collisions_keep_all_entries(self):
        # With only 3 buckets, several of these keys must share a bucket.
        mapping = HashMapping(size=3)
        keys = ["A", "D", "G", "J", "M", "P", "S", "V"]
        for i, key in enumerate(keys):
            mapping.put(key, i * 10)
        for i, key in enumerate(keys):
            self.assertEqual(mapping.get(key), i * 10)
        self.assertEqual(len(mapping), len(keys))

    def test_growth_triggers_rehash_without_losing_entries(self):
        mapping = HashMapping(size=2)
        for i in range(50):
            mapping.put("P" + str(i), i)
        self.assertEqual(len(mapping), 50)
        for i in range(50):
            self.assertEqual(mapping.get("P" + str(i)), i)

    def test_explicit_rehash_keeps_entries(self):
        mapping = HashMapping(size=3)
        mapping.put("A", 10)
        mapping.put("D", 20)
        mapping.rehash()
        self.assertEqual(mapping.get("A"), 10)
        self.assertEqual(mapping.get("D"), 20)
        self.assertEqual(len(mapping), 2)


class TestStoreIntegration(unittest.TestCase):

    def setUp(self):
        # unittest runs setUp before every test, so each test gets a new store.
        self.store = Store()
        self.mouse = Product("P300", "Mouse", 29.99)
        self.keyboard = Product("P100", "Keyboard", 59.99)
        self.headphones = Product("P200", "Headphones", 39.99)
        self.store.add_product(self.mouse)
        self.store.add_product(self.keyboard)
        self.store.add_product(self.headphones)

    def test_merge_sort_products(self):
        self.store.merge_sort_products()
        expected = ["P100", "P200", "P300"]
        self.assertEqual([p.get_id() for p in self.store.products], expected)

    def test_quick_select_product(self):
        self.assertEqual(self.store.quick_select_product(1).get_id(), "P100")
        self.assertEqual(self.store.quick_select_product(2).get_id(), "P200")
        self.assertEqual(self.store.quick_select_product(3).get_id(), "P300")

    def test_find_product_uses_product_ids(self):
        self.assertEqual(self.store.find_product("P100"), self.keyboard)
        self.assertEqual(self.store.find_product("P100").get_name(), "Keyboard")
        self.assertIsNone(self.store.find_product("P999"))

    def test_duplicate_product_not_added(self):
        self.assertFalse(self.store.add_product(self.keyboard))
        self.assertEqual(len(self.store.products), 3)
        self.assertEqual(self.store.find_product("P100"), self.keyboard)


if __name__ == "__main__":
    unittest.main()