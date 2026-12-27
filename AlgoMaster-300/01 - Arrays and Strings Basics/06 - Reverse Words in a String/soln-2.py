class Solution:
    def reverseWords(self, s: str) -> str:
        words = []
        word = ""

        # Collect each non-space sequence as a word
        for char in s:
            if char != " ":
                word += char
            elif word:
                words.append(word)
                word = ""

        # Add the last word if string didn't end with a space
        if word:
            words.append(word)

        # Build the reversed sentence with single spaces between words
        reversed_parts = []
        for idx in range(len(words) - 1, -1, -1):
            if reversed_parts:
                reversed_parts.append(" ")
            reversed_parts.append(words[idx])

        return "".join(reversed_parts)

# Word-List Collection and Reverse Join
# Time Complexity: O(n) because each character is scanned once and each word is appended and joined once.
# Space Complexity: O(n) because the words list and output string hold the characters in s.