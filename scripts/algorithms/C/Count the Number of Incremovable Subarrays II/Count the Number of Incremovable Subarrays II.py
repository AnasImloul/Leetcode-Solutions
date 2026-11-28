# Runtime: 29 ms (Top 87.50%) | Memory: 32.60 MB (Top 12.50%)

class Solution:
    def incremovableSubarrayCount(self, nums: List[int]) -> int:
        nums = [0]+nums+[float('inf')]
        n = len(nums)
        for i in range(n-1):
            if nums[i] >= nums[i+1]:
                break
        else:
            return (n-2)*(n-1)//2
        for j in range(n-1, 0, -1):
            if nums[j-1] >= nums[j]:
                break
        l = 0
        r = j
        res = 0
        while l <= i:
            while r < n and nums[l] >= nums[r]:
                r += 1
            res += n - r
            l += 1
        return res
