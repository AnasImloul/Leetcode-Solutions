# Runtime: 61 ms (Top 85.33%) | Memory: 19.30 MB (Top 16.30%)

class Solution:
    def constructTransformedArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        return [nums[(i + x) % n] for i, x in enumerate(nums)]
