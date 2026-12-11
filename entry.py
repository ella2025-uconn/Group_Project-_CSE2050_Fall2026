
class Entry:
    def __init__(self, key, value):
        self.key = key
        self.value = value

class HashMapping:
    def __init__(self, size = 2):
        """ Initializes a bucket table"""
        self.size = size       
        self._len = 0                 
        self.list = [[] for i in range(self.size)]   

    
    def __len__(self):
        """Returns the number of items in buckets"""
        return self._len

    def put(self, key, value):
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
            self._rehash(self.size)


    def __contains__(self, key):
        """Returns True (False) if item is (is not) in the list"""
        idx = hash(key) % self.size
        bucket = self.list[idx]

        for entry in bucket:
            if entry.key == key: 
                return True
        return False


    def get(self, key):
        if not self.__contains__(key): raise KeyError("Key not found.")
        idx = hash(key) % self.size
        bucket = self.list[idx]
        for entry in bucket:
            if entry.key == key:
                return entry.value
        


    def _rehash(self, new_buckets):
        """Rehashes every item from a hash table with number of buckets to one with new_buckets"""
        new_li= [[] for _ in range(new_buckets)]

        for bucket in self.list:
            for entry in bucket:
                new_idx = hash(entry.key) % new_buckets
                new_li[new_idx].append(entry) 
        

        # Update self._L to point to the new list
        self.list = new_li

if __name__ == "__main__":
    h = HashMapping(2)
    h.put("A", 10)
    h.put("B", 20)

    print(len(h))
    print(h.size)
    print(h.get("A"))
    print(h.get("B"))