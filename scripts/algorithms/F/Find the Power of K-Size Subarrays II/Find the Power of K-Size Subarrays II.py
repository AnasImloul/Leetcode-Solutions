# Runtime: 159 ms (Top 31.37%) | Memory: 38.10 MB (Top 5.88%)

class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:

        is_consec = [a - b == 1 for a, b in zip(nums[1:], nums)]    # <-- 1)

        acc = list(accumulate(is_consec, 
                  lambda x,y: x+y if y == 1 else 1, initial = 1))   # <-- 2)

        return [num if cnt >= k else -1                             # <-- 3)
                   for num, cnt in zip(nums[k-1:], acc[k-1:])]
