# Runtime: 2 ms (Top 52.99%) | Memory: 19.10 MB (Top 73.02%)

class Solution:
    def minimumAverage(self, nums: List[int]) -> float:

        n, ans = len(nums), inf
        nums.sort()

        for left, rght in zip(nums[:n//2], nums[n-1: n//2-1: -1]):
            ans = min(ans, left + rght)

        return ans/2
