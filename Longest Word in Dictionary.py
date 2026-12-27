#Problem 2

# Inserts every word in words into the Trie starting at root, setting cur.end = True at the final character of each word.
# If len(word) < len(res), word can never beat res on length, so continue skips it.
# Walks down the Trie for each letter in word. If at any step not cur.end, it means that prefix is not a complete word in words—so word cannot be built one letter at a time from existing words, and the inner loop breaks.
# Update res: After the inner loop finishes, cur.end is True only if every prefix of word (including word itself) exists in words. It updates res if:
#     len(word) > len(res) (strictly longer), or
#     len(word) == len(res) and word < res (same length, lexicographically smaller).

#T: O(m), where m is the total number of characters across every word in words.
#S: O(m)

class TrieNode:
    def __init__(self):
        self.children = {}
        self.endWord = False

class Solution:
    def longestWord(self, words: list[str]) -> str:
        self.root = TrieNode()
        for word in words:
            curr = self.root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.endWord = True

        res = ''

        for word in words:
            if len(word) < len(res): 
                continue

            curr = self.root
            for c in word:
                curr = curr.children[c]
                if not curr.endWord:
                    break

            if curr.endWord and (len(word) > len(res) or (len(word) == len(res) and word < res)):
                    res = word

        return res