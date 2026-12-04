# Runtime: 1 ms (Top 51.05%) | Memory: 19.10 MB (Top 84.15%)

class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        A=([nums[0]], [nums[1]])
        for x in nums[2:]:
            A[A[0][-1]<=A[1][-1]].append(x)
        return A[0]+A[1]
