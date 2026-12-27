# Time Complexity : O(N*L) N: number of words, L: avg len of each word. Overall complexity
# Space Complexity : O(N*L)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use a single class implementation.
#          2. Whenever a class object is created, self stores the first object reference which can be used as root of the Trie.
#          3. In each function, keep checking for the next char node in the curr node's children. Return False or create the node based in the function.

class Trie:

    def __init__(self):
        self.children = {}
        self.isWord = False

    def insert(self, word: str) -> None: #Time and Space: O(L), L: len of the word
        curr = self
        for char in word:
            if char not in curr.children:
                curr.children[char] = Trie()
            curr = curr.children[char]
        curr.isWord = True


    def search(self, word: str) -> bool: #Time: O(L), and Space: O(1)
        curr = self
        for char in word:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return curr.isWord

    def startsWith(self, prefix: str) -> bool: #Time: O(L), and Space: O(1)
        curr = self
        for char in prefix:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return True
        


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)