# Runtime: 1 ms (Top 38.30%) | Memory: 19.10 MB (Top 79.31%)

class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        return sum(x%3!=0 for x in nums)
