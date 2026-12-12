
class Entry:
    """Holds Key-value pairs that are stored in a HashMapping bucket.

    Holds one key and its associated value. Entries that hash to the same
    bucket are kept together in that bucket's chain.
    """
    
    def __init__(self, key, value):
        """Creates a key value pair"""
        self.key = key
        self.value = value

