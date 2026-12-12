import unittest
from product import Product
from customer import Customer
from store import Store
from bst import BSTNode
from priority_queue import HeapPriorityQueue


def make_product(product_id, price):
    """Creates a brand new Product with the given id and price."""
    return Product(product_id, "Product " + product_id, price)


def build_tree(keys):
    """Builds a brand new BST with one new Product stored at each price key."""
    root = None
    for key in keys:
        product = make_product("P" + str(key), key)
        if root is None:
            root = BSTNode(key, [product])
        else:
            root = root.put(key, [product])
    return root


def keys_in_order(node):
    """Returns the keys of a BST in sorted order."""
    if node is None:
        return []
    return keys_in_order(node.left) + [node.key] + keys_in_order(node.right)


def make_store_with_orders(count):
    """Creates a brand new Store with `count` customers who each check out one order."""
    store = Store()
    orders = []
    for n in range(1, count + 1):
        customer = Customer("C" + str(n), "Customer " + str(n))
        product = make_product("P" + str(n), 10.0 * n)
        store.add_customer(customer)
        store.add_product(product)
        customer.get_cart().add_product(product)
        orders.append(store.checkout(customer.get_id()))
    return store, orders


class TestBST(unittest.TestCase):

    def test_get_existing_and_missing_key(self):
        root = build_tree([50, 30, 70])
        self.assertEqual(root.get(30).key, 30)
        self.assertEqual(root.get(70).value[0].get_id(), "P70")
        with self.assertRaises(KeyError):
            root.get(99)

    def test_duplicate_price_keeps_all_products(self):
        first = make_product("P100", 25.0)
        second = make_product("P200", 25.0)
        root = BSTNode(25.0, [first])
        root = root.put(25.0, [second])
        node = root.get(25.0)
        self.assertEqual([p.get_id() for p in node.value], ["P100", "P200"])
        self.assertEqual(root.weight, 1)

    def test_floor(self):
        root = build_tree([50, 30, 70, 20, 40, 60, 80])
        self.assertEqual(root.floor(50).key, 50)
        self.assertEqual(root.floor(55).key, 50)
        self.assertEqual(root.floor(1000).key, 80)
        self.assertEqual(root.floor(20).key, 20)
        self.assertIsNone(root.floor(19))

    def test_ceil(self):
        root = build_tree([50, 30, 70, 20, 40, 60, 80])
        self.assertEqual(root.ceil(50).key, 50)
        self.assertEqual(root.ceil(55).key, 60)
        self.assertEqual(root.ceil(1).key, 20)
        self.assertEqual(root.ceil(80).key, 80)
        self.assertIsNone(root.ceil(81))

    def test_single_node_tree(self):
        product = make_product("P100", 10.0)
        root = BSTNode(10.0, [product])
        self.assertEqual(root.get(10.0).value[0].get_id(), "P100")
        self.assertEqual(root.floor(10.0).key, 10.0)
        self.assertEqual(root.ceil(10.0).key, 10.0)
        self.assertIsNone(root.floor(9.0))
        self.assertIsNone(root.ceil(11.0))
        self.assertIsNone(root.remove(10.0))

    def test_remove_leaf(self):
        root = build_tree([50, 30, 70, 20, 40, 60, 80])
        root = root.remove(20)
        self.assertEqual(keys_in_order(root), [30, 40, 50, 60, 70, 80])
        self.assertEqual(root.weight, 6)
        with self.assertRaises(KeyError):
            root.get(20)

    def test_remove_node_with_one_child(self):
        root = build_tree([50, 30, 70, 20])
        root = root.remove(30)
        self.assertEqual(keys_in_order(root), [20, 50, 70])
        self.assertEqual(root.weight, 3)
        self.assertEqual(root.get(20).key, 20)
        with self.assertRaises(KeyError):
            root.get(30)

    def test_remove_node_with_two_children(self):
        root = build_tree([50, 30, 70, 20, 40, 60, 80])
        root = root.remove(50)
        self.assertEqual(keys_in_order(root), [20, 30, 40, 60, 70, 80])
        self.assertEqual(root.weight, 6)
        with self.assertRaises(KeyError):
            root.get(50)
        self.assertEqual(root.get(60).value[0].get_id(), "P60")


class TestRotations(unittest.TestCase):

    def test_rotate_left(self):
        root = build_tree([1, 2, 3])        # chain leaning right
        new_root = root.rotate_left(None)
        self.assertEqual(new_root.key, 2)
        self.assertEqual(new_root.left.key, 1)
        self.assertEqual(new_root.right.key, 3)
        self.assertEqual(new_root.weight, 3)
        self.assertEqual(keys_in_order(new_root), [1, 2, 3])

    def test_rotate_right(self):
        root = build_tree([3, 2, 1])        # chain leaning left
        new_root = root.rotate_right(None)
        self.assertEqual(new_root.key, 2)
        self.assertEqual(new_root.left.key, 1)
        self.assertEqual(new_root.right.key, 3)
        self.assertEqual(new_root.weight, 3)
        self.assertEqual(keys_in_order(new_root), [1, 2, 3])

    def test_rotation_reconnects_to_parent(self):
        parent = build_tree([10, 20, 30])   # chain 10 -> 20 -> 30
        child = parent.right
        new_child = child.rotate_left(parent)
        self.assertEqual(new_child.key, 30)
        self.assertIs(parent.right, new_child)
        self.assertEqual(keys_in_order(parent), [10, 20, 30])

    def test_put_triggers_rotation_when_one_side_too_heavy(self):
        root = build_tree([1, 2, 3, 4, 5, 6, 7, 8])
        self.assertNotEqual(root.key, 1)    # the lopsided chain was rotated
        self.assertEqual(root.weight, 8)
        self.assertEqual(keys_in_order(root), [1, 2, 3, 4, 5, 6, 7, 8])
        for key in range(1, 9):
            self.assertEqual(root.get(key).key, key)

    def test_balanced_inserts_do_not_rotate(self):
        root = build_tree([50, 30, 70])
        self.assertEqual(root.key, 50)
        self.assertEqual(root.left.key, 30)
        self.assertEqual(root.right.key, 70)


class TestHeapPriorityQueue(unittest.TestCase):

    def test_insert_find_min_and_remove_min_order(self):
        pq = HeapPriorityQueue()
        pq.insert("Order A - Standard", 3)
        pq.insert("Order B - Overnight", 1)
        pq.insert("Order C - Expedited", 2)
        pq.insert("Order D - Overnight", 1)
        self.assertEqual(pq.find_min(), "Order B - Overnight")
        self.assertEqual(pq.remove_min(), "Order B - Overnight")
        self.assertEqual(pq.remove_min(), "Order D - Overnight")
        self.assertEqual(pq.remove_min(), "Order C - Expedited")
        self.assertEqual(pq.remove_min(), "Order A - Standard")

    def test_empty_queue(self):
        pq = HeapPriorityQueue()
        self.assertTrue(pq.is_empty())
        self.assertEqual(len(pq), 0)
        with self.assertRaises(IndexError):
            pq.find_min()
        with self.assertRaises(IndexError):
            pq.remove_min()

    def test_equal_priorities_keep_insertion_order(self):
        pq = HeapPriorityQueue()
        for name in ["first", "second", "third", "fourth", "fifth"]:
            pq.insert(name, 2)
        removed = [pq.remove_min() for _ in range(5)]
        self.assertEqual(removed, ["first", "second", "third", "fourth", "fifth"])

    def test_len_and_find_min_does_not_remove(self):
        pq = HeapPriorityQueue()
        pq.insert("a", 3)
        pq.insert("b", 1)
        self.assertEqual(len(pq), 2)
        self.assertFalse(pq.is_empty())
        self.assertEqual(pq.find_min(), "b")
        self.assertEqual(len(pq), 2)
        pq.remove_min()
        self.assertEqual(len(pq), 1)

    def test_invalid_priority_raises_value_error(self):
        pq = HeapPriorityQueue()
        with self.assertRaises(ValueError):
            pq.insert("bad", 0)
        with self.assertRaises(ValueError):
            pq.insert("bad", 4)
        self.assertTrue(pq.is_empty())

    def test_many_items_come_out_in_priority_then_insertion_order(self):
        pq = HeapPriorityQueue()
        entries = [(n, (n * 7) % 3 + 1) for n in range(40)]
        for item, priority in entries:
            pq.insert(item, priority)
        expected = [item for item, priority in sorted(entries, key=lambda e: e[1])]
        removed = [pq.remove_min() for _ in range(len(entries))]
        self.assertEqual(removed, expected)


class TestStoreIntegration(unittest.TestCase):

    def test_price_lookup_floor_and_ceil(self):
        store = Store()
        store.add_product(make_product("P100", 50.0))
        store.add_product(make_product("P200", 25.0))
        store.add_product(make_product("P300", 80.0))
        self.assertEqual(store.find_product_at_or_below_price(60).get_id(), "P100")
        self.assertEqual(store.find_product_at_or_above_price(60).get_id(), "P300")
        self.assertEqual(store.find_product_at_or_below_price(25.0).get_id(), "P200")
        self.assertEqual(store.find_product_at_or_above_price(80.0).get_id(), "P300")

    def test_price_lookup_outside_stored_range(self):
        store = Store()
        store.add_product(make_product("P100", 50.0))
        store.add_product(make_product("P200", 25.0))
        store.add_product(make_product("P300", 80.0))
        self.assertIsNone(store.find_product_at_or_below_price(10))
        self.assertEqual(store.find_product_at_or_above_price(10).get_id(), "P200")
        self.assertIsNone(store.find_product_at_or_above_price(100))
        self.assertEqual(store.find_product_at_or_below_price(100).get_id(), "P300")

    def test_price_lookup_on_empty_store_and_same_price_products(self):
        empty_store = Store()
        self.assertIsNone(empty_store.find_product_at_or_below_price(50))
        self.assertIsNone(empty_store.find_product_at_or_above_price(50))

        store = Store()
        store.add_product(make_product("P100", 30.0))
        store.add_product(make_product("P200", 30.0))
        self.assertEqual(store.find_product_at_or_below_price(30.0).get_id(), "P100")
        self.assertEqual(store.find_product_at_or_above_price(30.0).get_id(), "P100")

    def test_priority_orders_processed_by_priority_then_insertion(self):
        store, orders = make_store_with_orders(4)
        order1, order2, order3, order4 = orders
        self.assertTrue(store.add_priority_order(order1.get_id(), 3))
        self.assertTrue(store.add_priority_order(order2.get_id(), 1))
        self.assertTrue(store.add_priority_order(order3.get_id(), 2))
        self.assertTrue(store.add_priority_order(order4.get_id(), 1))
        self.assertEqual(store.process_priority_order().get_id(), order2.get_id())
        self.assertEqual(store.process_priority_order().get_id(), order4.get_id())
        self.assertEqual(store.process_priority_order().get_id(), order3.get_id())
        self.assertEqual(store.process_priority_order().get_id(), order1.get_id())
        self.assertIsNone(store.process_priority_order())

    def test_invalid_order_or_priority_is_rejected(self):
        store, orders = make_store_with_orders(1)
        self.assertFalse(store.add_priority_order("O999", 1))
        self.assertFalse(store.add_priority_order(orders[0].get_id(), 0))
        self.assertFalse(store.add_priority_order(orders[0].get_id(), 4))
        self.assertIsNone(store.process_priority_order())

    def test_rush_order_is_not_processed_a_second_time(self):
        store, orders = make_store_with_orders(3)
        order1, order2, order3 = orders
        self.assertTrue(store.add_priority_order(order2.get_id(), 1))
        self.assertEqual(store.process_next_order().get_id(), order1.get_id())
        self.assertEqual(store.process_next_order().get_id(), order3.get_id())
        self.assertIsNone(store.process_next_order())
        self.assertEqual(store.process_priority_order().get_id(), order2.get_id())
        self.assertEqual(order2.get_status(), "PROCESSING")

    def test_milestone_4_features_still_work(self):
        store = Store()
        store.add_product(make_product("P300", 29.99))
        store.add_product(make_product("P100", 59.99))
        store.add_product(make_product("P200", 39.99))
        self.assertEqual(store.find_product("P100").get_id(), "P100")
        self.assertIsNone(store.find_product("P999"))
        store.merge_sort_products()
        self.assertEqual([p.get_id() for p in store.products], ["P100", "P200", "P300"])
        self.assertEqual(store.quick_select_product(2).get_id(), "P200")


if __name__ == "__main__":
    unittest.main()