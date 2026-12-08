# Runtime: 0 ms (Top 100.00%) | Memory: 19.40 MB (Top 12.06%)

class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        A=[0, 0]
        for c in word:
            idx=ord(c)
            isLower=idx>=97
            A[isLower]|=(1<<(31&idx))
        return (A[0]&A[1]).bit_count()
