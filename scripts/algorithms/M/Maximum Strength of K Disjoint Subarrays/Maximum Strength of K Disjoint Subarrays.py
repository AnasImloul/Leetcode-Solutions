# Runtime: 1698 ms (Top 54.69%) | Memory: 65.90 MB (Top 40.62%)

class Solution:
    def maximumStrength(self, nums: List[int], k: int) -> int:
        dp = [[0] * (len(nums) + 1) for _ in range(k + 1)]
        for i in range(1, k + 1):
            maxsum = -float('inf')
            curr = -float('inf')
            multiplier = k + 1 - i if i % 2 == 1 else i - 1 - k
            for j in range(i - 1, len(nums)):
                curr = max(curr + nums[j] * multiplier, dp[i - 1][j] + nums[j] * multiplier)
                maxsum = max(maxsum, curr)
                dp[i][j + 1] = maxsum
        return dp[-1][-1]
