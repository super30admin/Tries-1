# Time Complexity : O(N*L)
# Space Complexity : O(N*L)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Define a Trie class and set its object attributes.
#          2. Define a insert function and create the Trie structure for the given words.
#          3. Define a search function and use BFS on reversed child nodes, so the lexicographically smallest one is formed at the end.

class Trie:
    def __init__(self):
        self.children = [None] * 26
        self.isWord = False
        self.word = None
    
    def insert(self, word):
        curr = self
        for char in word:
            if not curr.children[ord(char) - ord('a')]:
                curr.children[ord(char) - ord('a')] = Trie()
            curr = curr.children[ord(char) - ord('a')]
        curr.isWord = True
        curr.word = word
    
    def search(self):
        curr = self
        q = deque([curr])
        word = ""
        while q:
            node = q.popleft()
            for child in node.children[::-1]:
                if child and child.isWord:
                    word = child.word
                    q.append(child)
        return word

class Solution:
    def longestWord(self, words: list[str]) -> str:
        trie = Trie()
        for word in words:
            trie.insert(word)
        
        return trie.search()
        

        