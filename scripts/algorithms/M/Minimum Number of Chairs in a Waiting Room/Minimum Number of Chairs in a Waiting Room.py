# Runtime: 3 ms (Top 6.41%) | Memory: 19.30 MB (Top 18.66%)

class Solution:
    def minimumChairs(self, s: str) -> int:

        arr = map(lambda x: 1 if x == 'E' else -1, s) 
        return max(accumulate(arr))
