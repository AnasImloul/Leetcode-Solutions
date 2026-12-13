# Runtime: 103 ms (Top 7.83%) | Memory: 24.90 MB (Top 11.30%)

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        i = 0
        flips = 0

        while i < n:
            nums[i] = 1 - nums[i] if flips % 2 == 1 else nums[i]

            if nums[i] == 0:
                flips += 1

            i += 1

        return flips
