class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        s_to_t: dict[str, str] = {}
        t_to_s: dict[str, str] = {}

        for i in range(len(s)):
            ch_s = s[i]
            ch_t = t[i]

            if ch_s not in s_to_t and ch_t not in t_to_s:
                # Establish a new one-to-one mapping in both directions
                s_to_t[ch_s] = ch_t
                t_to_s[ch_t] = ch_s
            elif s_to_t.get(ch_s) != ch_t or t_to_s.get(ch_t) != ch_s:
                return False

        return True

# Bidirectional Character Hash Maps
# Time Complexity: O(n) because we scan both strings of length n once with O(1) dictionary lookups.
# Space Complexity: O(k) because both dictionaries store up to k unique characters from s and t.