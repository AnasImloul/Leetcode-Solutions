# Runtime: 71 ms (Top 43.95%) | Memory: 27.70 MB (Top 6.28%)

class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n

        for i in range(1, n):
            if nums[i-1] != nums[i]:
                dp[i] = dp[i - 1] + 1

        return sum(dp)
