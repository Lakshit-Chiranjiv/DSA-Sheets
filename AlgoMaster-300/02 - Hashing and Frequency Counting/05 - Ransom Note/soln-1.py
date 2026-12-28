class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        note_counts: dict[str, int] = {}
        mag_counts: dict[str, int] = {}

        for ch in ransomNote:
            note_counts[ch] = note_counts.get(ch, 0) + 1

        for ch in magazine:
            mag_counts[ch] = mag_counts.get(ch, 0) + 1

        # Every character in ransomNote needs at least that many copies in magazine
        for ch, needed in note_counts.items():
            if mag_counts.get(ch, 0) < needed:
                return False

        return True

# Dual Frequency Hash Maps
# Time Complexity: O(n + m) because we count characters in ransomNote (length n) and magazine (length m), then check unique note characters.
# Space Complexity: O(k) because the dictionaries store up to k unique characters across both strings.