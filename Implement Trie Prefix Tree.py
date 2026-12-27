#Problem 1

# Insert(word)
# Start from the root.
# For each character in the word:
#   If the child node doesn’t exist, create it.
#   Move to the child.
# After processing all characters, mark endOfWord = true.

# Search(word)
# Start from the root.
# For each character:
#   Move to the corresponding child.
#   If missing, return false.
# After traversal:
#   Return true only if endOfWord is true.

# StartsWith(prefix)
# Start from the root.
# Traverse characters of the prefix.
# If all characters exist in sequence, return true.
# No need to check endOfWord.


#T: O(n), for each function call.
#S: O(n)

class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endOfWord = True

    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return curr.endOfWord

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return True


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)