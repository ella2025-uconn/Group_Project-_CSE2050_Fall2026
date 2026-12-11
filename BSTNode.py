class BSTself:

    def __init__(self,key, value):
        "Intializes the Constructor for Binary Search Tree"
        self.key = key
        self.value = value
        self.left = None   
        self.right = None  
        self.weight = 1   
    

    def get(self, key):
        """ """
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
    """ """
    if self.key == key:
        self.value = value

    elif self.key > key:  # searches the lefthand side
        if self.left:
            self.left.put(key, value, parent=self)
        else:
            self.left = BSTself(key, value)

    elif self.key < key: # searches the righthand side of the binary tree
        if self.right:
            self.right.put(key, value, parent=self)
        else:
            self.right = BSTself(key, value)

    left_w, right_w = self.update_weight()

    if (max(left_w, right_w) + 1) / (min(left_w, right_w) + 1) >= 4:
        if left_w > right_w:
            return self.rotate_right(parent)
        else:
            return self.rotate_left(parent)

    return self

def _update_weight(self):
    """ """
    left_w = self.left.weight if self.left else 0
    right_w = self.right.weight if self.right else 0
    self.weight = left_w + right_w + 1
    return left_w, right_w

def floor(self,key):
    """ """
    if self.key == key: return self
    if self.key > key:
    return self.left.floor(key) if self.left else return None
    if self.key < key:
        if self.right:
            temp_self = self.right.floor(key)
            return temp_self if temp_self else return self
    else: return self
def ceil(self, key):

    if self.key == key: return self

    if self.key < key:
        if self.left: return self.left.ceil(key)
        else: return None
        if self.key > key:
            if self.right:
                temp_self = self.right.ceil(key)
                return temp_self if temp_self else return self
        else: return self

    def remove(self,key):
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
        """rotates the binary search tree"""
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
        old, new = self, self.left
        old.left = new.right
        new.right = old

        old.update_weight()
        new.update_weight()

        if parent:
            left_child = self.key < parent.key
            if left_child:
                parent.left = new
            else:
                parent.right = new

        return new