# Runtime: 3 ms (Top 73.51%) | Memory: 19.00 MB (Top 98.38%)

class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:

        acc = nums

        for i in range(1,len(nums)+1):

            if max(acc) >= k: return i
            acc = [x|y for x,y in zip(acc, nums[i:])]

        return -1
