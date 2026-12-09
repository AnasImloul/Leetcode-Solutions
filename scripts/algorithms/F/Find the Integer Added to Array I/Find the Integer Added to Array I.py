# Runtime: 0 ms (Top 100.00%) | Memory: 19.20 MB (Top 61.64%)

class Solution:
    def addedInteger(self, n1: List[int], n2: List[int]) -> int:
        return min(n2) - min(n1)
