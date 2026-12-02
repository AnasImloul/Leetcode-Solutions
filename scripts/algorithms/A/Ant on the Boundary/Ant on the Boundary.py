# Runtime: 51 ms (Top 78.27%) | Memory: 19.40 MB (Top 20.54%)

class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        return sum(n == 0 for n in accumulate(nums))
