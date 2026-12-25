# Runtime: 0 ms (Top 100.00%) | Memory: 19.00 MB (Top 81.40%)

class Solution:
    def smallestNumber(self, n: int) -> int:
        while n & (n + 1):
            n |= n + 1
        return n
