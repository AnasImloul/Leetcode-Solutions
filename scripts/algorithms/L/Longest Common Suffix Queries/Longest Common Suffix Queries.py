# Runtime: 1449 ms (Top 48.97%) | Memory: 149.70 MB (Top 71.37%)

class TrieNode:
    __slots__ = ['children', 'bestLen', 'bestIdx']

    def __init__(self):
        self.children = {}
        self.bestLen = float('inf')
        self.bestIdx = float('inf')

class Solution:
    def stringIndices(self, wordsContainer: List[str], wordsQuery: List[str]) -> List[int]:
        root = TrieNode()

        for i, word in enumerate(wordsContainer):
            n = len(word)
            curr = root

            if n < curr.bestLen or (n == curr.bestLen and i < curr.bestIdx):
                curr.bestLen = n
                curr.bestIdx = i

            for char in reversed(word):
                if char not in curr.children:
                    curr.children[char] = TrieNode()

                curr = curr.children[char]

                if n < curr.bestLen or (n == curr.bestLen and i < curr.bestIdx):
                    curr.bestLen = n
                    curr.bestIdx = i

        ans = []

        for query in wordsQuery:
            curr = root

            for char in reversed(query):
                if char not in curr.children:
                    break
                curr = curr.children[char]

            ans.append(curr.bestIdx)

        return ans
