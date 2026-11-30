# Runtime: 12 ms (Top 98.44%) | Memory: 33.60 MB (Top 35.94%)

class Solution:
    def minimumArrayLength(self, nums: List[int]) -> int:

        gcd_ = gcd(*nums)

        ans = (nums.count(gcd_)+1)//2

        return ans if ans else 1
