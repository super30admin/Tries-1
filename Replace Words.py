#Problem 3

# First we build a Trie using all the words from the dictionary.
# Then we go word by word in the sentence and check for the shortest prefix match in the Trie.
# If a match is found, we use that word; if not, we keep the original word.

#T: O(M * L + N * L)
#S: O(M * L + N * L), where M is the number of words in dictionary, N is number of words in sentence and L is the average word length.

class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class Solution:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endOfWord = True

    def getShortestVersion(self, word):
        curr = self.root
        sb = []
        for c in word:
            if c not in curr.children or curr.endOfWord:
                break
            sb.append(c)
            curr = curr.children[c]
        if curr.endOfWord:
            return ''.join(sb)
        return word

    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        for word in dictionary:
            self.insert(word)

        splitArr = sentence.split(" ")
        result = []

        for i in range(len(splitArr)):
            word = splitArr[i]
            result.append(self.getShortestVersion(word))

        return " ".join(result)