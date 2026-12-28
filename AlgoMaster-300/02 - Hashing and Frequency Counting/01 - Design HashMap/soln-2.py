class MyHashMap:

    def __init__(self):
        # Prime bucket count reduces hash collisions across keys
        self.size = 1009
        # Each bucket holds [key, value] pairs to resolve collisions via chaining
        self.mp = [[] for _ in range(self.size)]

    def put(self, key: int, value: int) -> None:
        # Map key to its target bucket index
        idx = key % self.size
        # Update value in place if the key already exists in this bucket
        for pair in self.mp[idx]:
            if pair[0] == key:
                pair[1] = value
                return
        # Append new [key, value] pair when key is not present
        self.mp[idx].append([key, value])

    def get(self, key: int) -> int:
        # Map key to its target bucket index
        idx = key % self.size
        # Scan only the matching bucket for the exact key
        for k, v in self.mp[idx]:
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        # Map key to its target bucket index
        idx = key % self.size
        bucket = self.mp[idx]
        # Remove the matching [key, value] entry from the bucket if found
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return

# Separate Chaining Bucket HashMap
# Time Complexity: O(1) average per operation; O(n) worst case if all keys collide into one bucket.
# Space Complexity: O(n + m) where n is stored entries and m is bucket count.