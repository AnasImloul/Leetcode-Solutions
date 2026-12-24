# Runtime: 11 ms (Top 97.31%) | Memory: 19.40 MB (Top 9.54%)

class Solution:
    def minimumSumSubarray(self, nums: list[int], l: int, r: int) -> int:
        pre = [0, *accumulate(nums)]  # pre[i] = sum(nums[:i])
        sums = (pre[i + k] - pre[i] for k in range(l, r + 1) for i in range(len(pre) - k))  # every subarray of length k
        return min((s for s in sums if s > 0), default=-1)
