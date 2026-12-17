# Runtime: 1206 ms (Top 10.65%) | Memory: 38.90 MB (Top 20.12%)

from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        ans = 2

        left = [2] * n
        right = [2] * n

        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                right[i] = right[i + 1] + 1

        for i in range(n):
            ans = max(ans, max(left[i], right[i]))

            if i == 0:
                ans = max(ans, 1 + right[i + 1])
            elif i == n - 1:
                ans = max(ans, 1 + left[i - 1])
            else:
                ans = max(ans, 1 + left[i - 1])
                ans = max(ans, 1 + right[i + 1])

                diff = nums[i + 1] - nums[i - 1]

                if diff % 2 == 0:
                    req = diff // 2
                    leftLen = 1
                    rightLen = 1

                    if i >= 2 and nums[i - 1] - nums[i - 2] == req:
                        leftLen = left[i - 1]

                    if i < n - 2 and nums[i + 2] - nums[i + 1] == req:
                        rightLen = right[i + 1]

                    ans = max(ans, 1 + leftLen + rightLen)

        return ans
