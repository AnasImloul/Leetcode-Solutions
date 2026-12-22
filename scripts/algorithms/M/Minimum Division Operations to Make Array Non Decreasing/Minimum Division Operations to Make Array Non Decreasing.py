# Runtime: 92 ms (Top 69.70%) | Memory: 32.30 MB (Top 71.21%)

class Solution:
    def minOperations(self, nums: List[int], ans = 0) -> int:

        @lru_cache(2000)
        def least_prime(num: int) -> int:

            if num % 2 == 0: return 2

            for prime in range(3, isqrt(num) + 1, 2):
                if num % prime == 0: return prime

            return num


        for i in range(len(nums) - 2, -1, -1):
            if nums[i] <= nums[i + 1]: continue

            nums[i] = least_prime(nums[i])
            if nums[i] > nums[i + 1]: return -1

            ans += 1
        return ans
