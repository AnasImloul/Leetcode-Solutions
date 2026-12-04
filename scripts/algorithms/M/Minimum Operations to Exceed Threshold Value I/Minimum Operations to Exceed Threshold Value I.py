# Runtime: 0 ms (Top 100.00%) | Memory: 19.00 MB (Top 96.48%)

class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        return sum(n < k for n in nums)
