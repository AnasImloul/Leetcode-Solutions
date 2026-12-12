# Runtime: 35 ms (Top 85.04%) | Memory: 31.60 MB (Top 92.91%)

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = b = 0  # the largest and the second largest |x|
        for x in map(abs, nums):
            if x > a:
                a, b = x, a
            elif x > b:
                b = x
        return a * b * 10**5
