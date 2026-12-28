class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        available: dict[str, int] = {}

        for ch in magazine:
            available[ch] = available.get(ch, 0) + 1

        for ch in ransomNote:
            if available.get(ch, 0) == 0:
                return False
            # Consume one copy of ch from the magazine supply
            available[ch] -= 1

        return True

# Single-Map Inventory Decrement
# Time Complexity: O(n + m) because we scan magazine (length m) once and scan at most all of ransomNote (length n).
# Space Complexity: O(k) because the dictionary stores at most k unique characters from magazine.