# Runtime: 2 ms (Top 50.80%) | Memory: 20.30 MB (Top 61.13%)

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i = 1
        for index in range(1, len(nums)):
            if(nums[index] != nums[index-1]):
                nums[i] = nums[index]
                i += 1
        return i
