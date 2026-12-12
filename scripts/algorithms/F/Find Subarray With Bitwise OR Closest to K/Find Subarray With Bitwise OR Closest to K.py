# Runtime: 719 ms (Top 40.78%) | Memory: 50.60 MB (Top 8.74%)

class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:

        # record all subarray OR values that is ending with nums[i - 1]
        # then these OR values can OR with nums[i] can get all subarray OR values that is ending with nums[i]

        # dp: contains all OR values that is ending with nums[i]
        dp = set()
        n = len(nums)

        # result: contains all subarray distinct OR values
        result = set()

        for i in range(n):
            new_dp = set()

            # single nums[i] can be a subarray
            new_dp.add(nums[i])

            # using nums[i] to update all subarray OR values ending with nums[i - 1] to the subarray ending with nums[i]
            for mask in dp:
                new_dp.add(mask | nums[i])

            # update all possible subarray result
            result |= new_dp
            dp = new_dp

        return min(abs(val - k) for val in result)
