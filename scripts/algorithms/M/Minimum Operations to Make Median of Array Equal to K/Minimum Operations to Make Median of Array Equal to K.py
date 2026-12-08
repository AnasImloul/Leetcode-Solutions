# Runtime: 93 ms (Top 41.84%) | Memory: 39.80 MB (Top 5.67%)

class Solution:
    def minOperationsToMakeMedianK(self, nums: List[int], k: int) -> int:

        n = len(nums)
        nums.sort()
        medIdx = n//2
        median = nums[medIdx]

        if median < k:
            return sum(k - num for num in nums[medIdx:n]  if num < k)

        if median > k:
            return sum(num - k for num in nums[:medIdx+1] if num > k)

        return 0          # median == k
