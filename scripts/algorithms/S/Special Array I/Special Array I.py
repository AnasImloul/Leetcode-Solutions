# Runtime: 2 ms (Top 28.47%) | Memory: 19.20 MB (Top 58.66%)

class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        for i in range(1, len(nums)) :
            if nums[i - 1] % 2 == nums[i] % 2 :
                return False

        return True
