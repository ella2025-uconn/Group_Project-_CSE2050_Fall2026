from order import Order
from stack import Stack
from order_queue import OrderQueue
from customer import Customer
from product import Product
from hash_mapping import HashMapping
from bst import BSTNode
from priority_queue import HeapPriorityQueue
import algorithms



class Store:
    
    """A store class with customers and products. You can add and find both customers and products"""

    def __init__(self):
        """Initializes a store class with empty list of products and customers"""
        self.products = []
        self.customers = []
        self.orders = []
        self.processed_orders = Stack()
        self.order_queue = OrderQueue()  # Initialize an empty order queue
        self.order_counter = len(self.orders)  # Initialize order counter based on existing orders
        self.coin_cache = {} # Initializes a coin change history for calculate change
        self.inventory = HashMapping() # Initializes an empty Hashmap to store products and their ids
        self.price_bst = None # Initializes a Binary Search Tree to store prices and items priced at those keys
        self.priority_queue = HeapPriorityQueue() # Initalizes a Priority Queue 
        self.rush_order_ids = set() #used to keep track of priority orders

    def add_product(self, product):
        """Add products to the store's product lists"""
        for item in self.products:
            if item.get_id() == product.get_id(): #If an item in the store has the same product id as the product you want to add, it will not add the item
                return False

        self.products.append(product)
        self.inventory.put(product.get_id(), product) # adds product to inventory(Hash Map)
        if self.price_bst is None : # for first price adds a new BST Node
            self.price_bst = BSTNode(product.get_price(), product)
        else:
            self.price_bst.put(product.get_price(), product) #adds price to BST and any products attached to it
        return True

    
    def find_product(self, product_id):
        """Uses hashmap to find the product by the product id"""
        try:
            return self.inventory.get(product_id)
        except:
            return None


    def add_customer(self, customer):
        """Adds a new customer to the Store's customer list"""
        for c in self.customers:
            if c.get_id() == customer.get_id():
                return False

        self.customers.append(customer)
        return True

    def find_customer(self, customer_id):
        """Finds a customer in the store by their customer id"""
        for c in self.customers:
            if c.get_id() == customer_id:
                return c
        return None

    def find_order(self, order_id):
        """Finds an order in the store by its order id"""
        for order in self.orders:
            if order.get_id() == order_id:
                return order
        return None

    def get_orders(self):
        """Returns the list of orders in the store"""
        return self.orders

    def checkout(self, customer_id):
        customer = self.find_customer(customer_id)
        if customer is None:
            return None  # Customer not found
        else:
            cart = customer.get_cart()
            if cart.is_empty():
                return None  # Cart is empty

            order_id = f"O{self.order_counter + 1}"  # Generate a new order ID (?)
            new_order = Order(order_id, customer, cart.get_items())
            self.orders.append(new_order) 
            self.order_queue.enqueue(new_order)  
            self.order_counter += 1  
            cart.clear()
            return new_order

    def process_next_order(self):
        """Processes the next order in the queue
        *Adjusted to a while loop skip over priority order"""
        while not self.order_queue.is_empty():
            order = self.order_queue.dequeue() 
            # skips priority orders in the regular order queue so its not processed twice
            if order.get_id() in self.rush_order_ids:
                continue 
            order.set_status("PROCESSING")  
            self.processed_orders.push(order)
            return order
        return None  # No orders to process

    def get_order_history(self):
        """Returns a list of all processed orders"""
        ord_hist = []
        for i in self.orders[::-1]:
            if i.status == "PROCESSING":
                ord_hist.append(i)
        return ord_hist

    def bubble_sort_products(self):
        """Bubble sorts products by id"""
        return algorithms.bubble_sort(self.products)

    def insertion_sort_products(self):
        """Insertion sorts products by id"""
        return algorithms.insertion_sort(self.products)

    def recursive_catalog_total(self):
        """Recursively adds the prices of items in the product list to get total price"""
        return algorithms.recursive_total_price(self.products)
    def calculate_change(self, coins, amount ):
        """Calculates the minimum number of coins needed to return change to a customer"""
        return algorithms.fewest_coins(coins, amount , self.coin_cache)
    def selection_sort_products(self):
        """Selection sorts products by id"""
        return algorithms.selection_sort(self.products) 
    def binary_search_product(self, product_id):
        """Uses binary search method to look for a product by id, returns product"""
        ind = algorithms.binary_search(self.products, product_id)
        if ind == -1:
            return None
        else: 
            return self.products[ind]
    def merge_sort_products(self):
        """Uses merge sort algorithm to sort products""" 
        algorithms.merge_sort(self.products)
    def quick_sort_products(self):
        """Uses quick sort algorithm to sort products""" 
        algorithms.quick_sort(self.products)
    def quick_select_product(self, k):
        """"Uses the quick select algorithm to look for and return the kth smallest value """
        return algorithms.quick_select(self.products, k)
    def find_product_at_or_below_price(self,price):
        """Returns greatest stored prices less than or equal to the price"""
        if self.price_bst is None: # checks and returns None if value is None
            return None
        node = self.price_bst.floor(price) 
        return node.value[0] if node else None #returns product if found else None
    def find_product_at_or_above_price(self,price):
        """Returns smallest stored prices greater than or equal to the price"""
        if self.price_bst is None: # checks and returns None if value is None
                    return None
        node = self.price_bst.ceil(price) 
        return node.value[0] if node else None #returns product if found else None
    def add_priority_order(self, order_id, priority):
        """ Uses the order_id to find and push the order out based on its priority
        ;returns True if order and priority valid else False"""
        order = self.find_order(order_id)
        if order is None or order_id in self.rush_order_ids: return False
        try:
            self.priority_queue.insert(order, priority)
        except ValueError:
            return False
        self.rush_order_ids.add(order_id)
        return True

    def process_priority_order(self):
        """Removes and Processes highest priority orders , if mutiple orders with most priority processes in order"""
        if self.priority_queue.is_empty(): return None
        order = self.priority_queue.remove_min()
        #Everything further than this point functions like orignal process_next_order function
        order.set_status("PROCESSING")
        self.processed_orders.push(order)
        return order
        




if __name__ == "__main__":
    store = Store()
    mouse = Product("P300", "Mouse", 29.99)
    keyboard = Product("P100", "Keyboard", 59.99)
    headphones = Product("P200", "Headphones", 39.99)
    store.add_product(mouse)
    store.add_product(keyboard)
    store.add_product(headphones)
    store.merge_sort_products()
    print([p.get_id() for p in store.products]) # Output: ['P100', 'P200', 'P300']
    print(store.quick_select_product(1).get_id()) # Output: P200
    store = Store()
    mouse = Product("P300", "Mouse", 29.99)
    keyboard = Product("P100", "Keyboard", 59.99)
    store.add_product(mouse)
    store.add_product(keyboard)
    print(store.find_product("P100").get_name()) # Output: Keyboard
    print(store.find_product("P999")) # Output: None
    