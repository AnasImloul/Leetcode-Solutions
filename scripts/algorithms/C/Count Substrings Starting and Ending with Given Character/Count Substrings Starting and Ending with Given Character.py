# Runtime: 1 ms (Top 66.67%) | Memory: 19.60 MB (Top 91.06%)

class Solution:
    def countSubstrings(self, s: str, c: str) -> int:

        n = s.count(c)

        return n*(n+1)//2
