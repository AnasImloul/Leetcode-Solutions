# Runtime: 1 ms (Top 63.18%) | Memory: 19.20 MB (Top 30.61%)

class Solution:
    def countKeyChanges(self, s: str, ans = 0) -> int:

        for a,b in pairwise(s.lower()):
            ans+= a != b

        return ans
