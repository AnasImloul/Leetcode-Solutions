# Runtime: 383 ms (Top 73.29%) | Memory: 35.80 MB (Top 27.42%)

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = [1] * n, [1] * n  # the non-decreasing run that ends at i, that starts at i
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(max(left) + 1, n)  # a whole run and one replaced neighbour
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:  # nums[i] replaced: two runs glued together
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans
