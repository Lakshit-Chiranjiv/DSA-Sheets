class MyHashMap:

    def __init__(self):
        # Parallel lists store keys and their corresponding values by index
        self.keys = []
        self.values = []

    def put(self, key: int, value: int) -> None:
        # Update existing key in place if found
        for i in range(len(self.keys)):
            if self.keys[i] == key:
                self.values[i] = value
                return
        # Append new key-value pair at matching indices
        self.keys.append(key)
        self.values.append(value)

    def get(self, key: int) -> int:
        # Linear scan to locate key and return its mapped value
        for i in range(len(self.keys)):
            if self.keys[i] == key:
                return self.values[i]
        return -1

    def remove(self, key: int) -> None:
        # Mark removed entry with -1 tombstone to keep index alignment
        for i in range(len(self.keys)):
            if self.keys[i] == key:
                self.values[i] = -1
                return

# Parallel List Linear Scan HashMap
# Time Complexity: O(n) per operation where n is the number of stored entries.
# Space Complexity: O(n) to store keys and values in two lists.