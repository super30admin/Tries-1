class Solution:
    def longestWord(self, words: List[str]) -> str:
        word_set = set(words)
        result = ""

        for word in sorted(words):
            valid = True

            # Check if every prefix exists
            for i in range(1, len(word)):
                if word[:i] not in word_set:
                    valid = False
                    break

            if valid and len(word) > len(result):
                result = word

        return result

# Time Complexity: O(N * L^2 + N log N * L)
# Space Complexity: O(N * L)