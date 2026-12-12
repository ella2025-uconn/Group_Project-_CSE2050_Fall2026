class PriorityEntry :
    """ Stores an Entry item and its priority. Stores equal priority in insertion order. """
    def __init__(self,item, priority, sequence = 0):
        """Creates an entry with item and it priority. Stores the sequence the items are added in """
        self.priority = priority
        self.item = item
        self.sequence = sequence

    def __lt__(self, other):
        """checks which item has priority over the other. If equal, checks which item came first"""
        if self.priority != other.priority:
          return self.priority < other.priority
        return self.sequence < other.sequence
    

class HeapPriorityQueue:
    """Heap priority queue stored as a complete binary tree list;
    Priorities are 1(highest), 2, 3(lowest) highest priorities are removed 
     first,  insert() uses _upheap and remove_min() uses
    _downheap to keep the heap order."""
    # tuple of valid priority queues 
    valid_priority_values = (1,2,3)
    def __init__(self):
        """ Initializes an empty heap queue , and counter at 0."""
        self._heap = []
        self._counter = 0
    def insert(self, item, priority):
        """ Checks if item priority is valid , add new entry to heap and _upheaps to 
        ensure correct heap order ; raises a value error otherwise."""
        if priority not in self.valid_priority_values :
            raise ValueError("priority must be 1, 2, or 3")
        entry = PriorityEntry(item, priority, self._counter)
        self._counter += 1
        self._heap.append(entry)
        self._upheap(len(self._heap) - 1)

    def _swap(self, i, j):
            """Swaps two entries in the heap list."""
            self._heap[i], self._heap[j] = self._heap[j], self._heap[i]

    def _upheap(self, i):
        """Moves the entry at i up until its parent is not larger."""
        while i > 0:
            parent = (i - 1) // 2
            if self._heap[i] < self._heap[parent]:
                self._swap(i, parent)
                i = parent
            else:
                break

    def _downheap(self, i):
        """Moves the entry at i down until neither child is smaller."""
        n = len(self._heap)
        while True:
            left, right = 2 * i + 1, 2 * i + 2
            smallest = i
            if left < n and self._heap[left] < self._heap[smallest]:
                smallest = left
            if right < n and self._heap[right] < self._heap[smallest]:
                smallest = right
            if smallest == i:
                break
            self._swap(i, smallest)
            i = smallest

    def find_min(self):
        """Returns item with the smallest priority"""
        return self._heap[0].item

    def remove_min(self):
        """removes and returns item with smallest priority and corrects the heap order"""
        self._swap(0, len(self._heap) - 1)
        entry = self._heap.pop()
        if self._heap:
            self._downheap(0)
        return entry.item
    def __len__(self):
        """returns length of heap queue"""
        return len(self._heap)
    def is_empty(self):
        """checks if _heap queue is empty"""
        return len(self._heap) == 0
