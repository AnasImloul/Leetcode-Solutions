# Runtime: 0 ms (Top 100.00%) | Memory: 19.30 MB (Top 32.65%)

class Solution:
    def minOperations(self, k: int) -> int:

        sqt = isqrt(k)

        return sqt - 1 + (k - 1) // sqt
