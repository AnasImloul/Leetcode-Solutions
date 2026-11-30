# Runtime: 1 ms (Top 67.53%) | Memory: 19.40 MB (Top 10.70%)

class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        return nums[0]+sum(heapq.nsmallest(2, nums[1:]))
