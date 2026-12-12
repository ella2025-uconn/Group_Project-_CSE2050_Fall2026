class BSTNode:
    """ Stores each Binary Search Tree item as a node. Each node holds a key(price)
      and its values(products at this price) are added with smaller prices stored in the left
        children  and larger prices stored in the right childrdren 
        The get and put functions find and add products to different prices.
        floor, ceil functions find the next largest or smallest key .
        remove functions removes key(price) and leaves rotation untouched
      The left and right rotation functions help rebalance the tree"""

    def __init__(self,key, value):
        "Intializes the Constructor for Binary Search Tree with a key and empty left and right hand side , and empty list for the values "
        self.key = key
        self.value = list(value) if isinstance(value, list) else [value]
        self.left = None   
        self.right = None  
        self.weight = 1   
    

    def get(self, key):
        """Searches for the left and right handside for the key and if not found , returns a Key Error """
        self = self
        if self.key == key:
            return self
        
        if self.key > key:
            if self.left:
                return self.left.get(key)
        
        if self.key < key:
            if self.right:
                return self.right.get(key)

        raise KeyError("Key not found.")
            
    def put(self, key, value, parent=None):
        """Add value under key (appending for an existing price); rotate if one side is >= 4x heavier."""
        if self.key == key:
            if isinstance(value, list):
                self.value.extend(value)
            else:
                self.value.append(value)
            return self

        old_weight = self.weight
        if key < self.key:
            if self.left:
                self.left.put(key, value, self)
            else:
                self.left = BSTNode(key, value)
        else:
            if self.right:
                self.right.put(key, value, self)
            else:
                self.right = BSTNode(key, value)

        left_w, right_w = self._update_weight()
        if self.weight == old_weight:      # no new node was added below
            return self

        if (max(left_w, right_w) + 1) / (min(left_w, right_w) + 1) >= 4:
            if left_w > right_w:
                return self.rotate_right(parent)
            return self.rotate_left(parent)
        return self

    def _update_weight(self):
        """ Helper method to updates the weight of the tree"""
        left_w = self.left.weight if self.left else 0
        right_w = self.right.weight if self.right else 0
        self.weight = left_w + right_w + 1
        return left_w, right_w

    def floor(self, key):
        """Return the node with the greatest key <= key, or None."""
        if self.key == key:
            return self
        if self.key > key:
            return self.left.floor(key) if self.left else None
        better = self.right.floor(key) if self.right else None
        return better if better else self
    def ceil(self, key):
            """Return the node with the smallest key >= key, or None."""
            if self.key == key:
                return self
            if self.key < key:
                return self.right.ceil(key) if self.right else None
            better = self.left.ceil(key) if self.left else None
            return better if better else self

    def remove(self,key):
        """Remove key; return the updated subtree root (None if empty). No rotations."""
        if key < self.key:
            if self.left is None:
                raise KeyError(key)
            self.left = self.left.remove(key)
        elif key > self.key:
            if self.right is None:
                raise KeyError(key)
            self.right = self.right.remove(key)
        else:
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left
            temp = self.right
            while temp.left is not None:
                temp = temp.left
            self.key, self.value = temp.key, temp.value
            self.right = self.right.remove(temp.key)
        self._update_weight()
        return self

    def rotate_left(self,parent):
        """rotates keys to the left of binary search tree to balance overload right"""
        old, new = self, self.right
        old.right = new.left
        new.left = old

        old._update_weight()
        new._update_weight()
        
        if parent:
            left_child = self.key < parent.key
            if left_child:
                parent.left = new
            else:
                parent.right = new

        return new
        

    def rotate_right(self,parent):
        """rotates keys to the right of binary search tree to balance overload left"""
        old, new = self, self.left
        old.left = new.right
        new.right = old

        old._update_weight()
        new._update_weight()

        if parent:
            left_child = self.key < parent.key
            if left_child:
                parent.left = new
            else:
                parent.right = new

        return new