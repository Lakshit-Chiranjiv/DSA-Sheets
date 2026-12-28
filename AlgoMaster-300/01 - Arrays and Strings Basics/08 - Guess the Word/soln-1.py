class Solution:
    def findSecretWord(self, words: list[str], master: "Master") -> None:
        def check(a: str, b: str) -> int:
            matches = 0
            for idx in range(6):
                if a[idx] == b[idx]:
                    matches += 1
            return matches

        def pick_best_guess(pool: list[str]) -> str:
            best_word = pool[0]
            best_worst_bucket = len(pool) + 1

            for cand in pool:
                buckets = [0] * 7
                for other in pool:
                    buckets[check(cand, other)] += 1
                # Minimize worst-case remaining candidates after this guess
                worst_bucket = max(buckets)
                if worst_bucket < best_worst_bucket:
                    best_worst_bucket = worst_bucket
                    best_word = cand

            return best_word

        candidates = words[:]
        while candidates:
            guess_word = pick_best_guess(candidates)
            k = master.guess(guess_word)
            if k == 6:
                return
            candidates = [w for w in candidates if check(w, guess_word) == k and w != guess_word]

# Minimax Candidate Filtering
# Time Complexity: O(g * m^2) where g is guesses taken and m is remaining candidates per step.
# Space Complexity: O(m) to store remaining candidates and match-count buckets.