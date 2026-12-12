from entry import Entry

class HashMapping:
    """Stores a Hash table that maps entries(key-value pairs)using buckets and chaining.
    Each key is hashed to a bucket index, and keys that collide are stored
    together in that bucket's chain of Entry objects. When the number of
    entries exceeds a load factor of .75 for the number of buckets, the table is rehashed
    into a larger set of buckets.
    """
    def __init__(self, size = 2):
        """ Initializes a Hashmap bucket table"""
        self.size = size       
        self._len = 0                 
        self.list = [[] for i in range(self.size)]   

    
    def __len__(self):
        """Returns the number of items in buckets"""
        return self._len

    def put(self, key, value):
        """Iterates through hashmap. If bucket has key it updates its value , otherwise it adds the key value pair to the hashmap
         and if it breaches the 75% load factor , it rehashes."""
        idx = hash(key) % self.size
        bucket = self.list[idx]
        for entry in bucket:
            if entry.key == key:
                entry.value = value
                return 

        bucket.append(Entry(key, value))
        self._len += 1

        if self._len/self.size >= .75:
            self.size *= 2
            self._rehash()


    def __contains__(self, key):
        """Returns True (False) if item is (is not) in the list"""
        idx = hash(key) % self.size
        bucket = self.list[idx]

        for entry in bucket:
            if entry.key == key: 
                return True
        return False


    def get(self, key):
        """Searches hashmap for key and if not found raises a key errore"""
        if not self.__contains__(key): raise KeyError("Key not found.")
        idx = hash(key) % self.size
        bucket = self.list[idx]
        for entry in bucket:
            if entry.key == key:
                return entry.value
        


    def _rehash(self):
        """Rehashes every item from a hash table with number of buckets to one with new_buckets"""
        new_buckets = self.size
        new_li= [[] for _ in range(new_buckets)]

        for bucket in self.list:
            for entry in bucket:
                new_idx = hash(entry.key) % new_buckets
                new_li[new_idx].append(entry) 
        

        # Update self._L to point to the new list
        self.list = new_li

if __name__ == "__main__":
    mapping = HashMapping(size=3)
    mapping.put("P100", "Keyboard")
    mapping.put("P200", "Headphones")
    print(mapping.get("P100")) # Output: Keyboard
    print("P200" in mapping) # Output: True
    print(len(mapping)) # Output: 2
    mapping.put("P100", "Wireless Keyboard")
    print(mapping.get("P100")) # Output: Wireless Keyboard
    try:
        mapping.get("P999")
    except KeyError:
        print("KeyError")

    mapping = HashMapping(size=3)
    mapping.put("A", 10)
    mapping.put("D", 20)
    print(mapping.get("A")) # Output: 10
    print(mapping.get("D")) # Output: 20
    print(len(mapping)) # Output: 2
    # Adding more entries may trigger rehashing.
    mapping.put("G", 30)
    mapping.put("J", 40)
    print(mapping.get("A")) # Output: 10
    print(mapping.get("J")) # Output: 40