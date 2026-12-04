# Runtime: 0 ms (Top 100.00%) | Memory: 19.20 MB (Top 33.98%)

class Solution:
    def isPossibleToSplit(self, nums: List[int]) -> bool:
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        for val in count.values():
            if val > 2:
                return False

        return True
