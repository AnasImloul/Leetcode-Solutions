# Runtime: 0 ms (Top 100.00%) | Memory: 19.30 MB (Top 30.00%)

class Solution:
    def minimumTimeToInitialState(self, word: str, k: int) -> int:

        ans = 1

        while not word.startswith(word[ans*k:]): ans+= 1

        return ans
