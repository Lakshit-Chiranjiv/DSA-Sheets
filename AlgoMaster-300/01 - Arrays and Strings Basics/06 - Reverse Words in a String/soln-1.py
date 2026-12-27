class Solution:
    def reverseWords(self, s: str) -> str:
        result = ""
        word = ""

        for char in s:
            if char != " ":
                word += char
            elif word:
                # Prepend completed word so earlier words shift right
                result = word + " " + result if result else word
                word = ""

        # Flush any trailing word at the end of the string
        if word:
            result = word + " " + result if result else word

        return result

# Front-Prepending Word Scan
# Time Complexity: O(n^2) in the worst case because rebuilding strings repeatedly copies characters across n steps.
# Space Complexity: O(n) because result and word store characters from the input string.