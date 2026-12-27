# Time Complexity : O((N + M) * L) N: len of dict, M: words in the sentence, L: avg length of words
# Space Complexity : O((N + M) * L)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Create trie of the dictionary words using the insert function.
#          2. For each word in the given sentence, navigate from trie root till a valid word fromt he dict is found using the isWord flag.
#          3. If a valid root word is found, replace the sentence word with the root word. Else, keep the original word from the sentence.

class Trie:
    def __init__(self):
        self.children = {}
        self.isWord = None
    
    def insert(self, word): #Time & Space: N*L
        curr = self
        for char in word:
            if char not in curr.children:
                curr.children[char] = Trie()
            curr = curr.children[char]
        curr.isWord = word
    
    def findRoot(self, word): #Time & Space: M*L & O(1)
        curr = self
        for char in word:
            if char in curr.children:
                if curr.children[char].isWord:
                    return curr.children[char].isWord
                curr = curr.children[char]
            else:
                return

class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        trie = Trie()
        for word in dictionary:
            trie.insert(word)
        
        s = sentence.split() #Time & Space: O(M*L)

        for i, w in enumerate(s):
            root = trie.findRoot(w)
            if root:
                s[i] = root
        
        return " ".join(s) #Time & Space: O(M*L)