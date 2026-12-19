# Runtime: 38 ms (Top 93.83%) | Memory: 34.20 MB (Top 69.14%)

class Solution:
    def findMaximumScore(self, nums: List[int], ans = 0) -> int:

        prev = nums.pop(0)

        for num in nums:
            ans+= prev 
            if num > prev: prev = num

        return ans
