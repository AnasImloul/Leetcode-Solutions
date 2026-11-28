# Runtime: 4 ms (Top 23.42%) | Memory: 19.50 MB (Top 14.14%)

class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        it = iter(sorted(nums))
        return reduce(concat, [(b, a) for a, b in zip(it, it)])
