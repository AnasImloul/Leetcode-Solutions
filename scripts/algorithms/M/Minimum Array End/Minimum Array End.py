# Runtime: 0 ms (Top 100.00%) | Memory: 19.30 MB (Top 32.39%)

class Solution:
    def minEnd(self, n: int, x: int) -> int:
        result = x
        remaining = n - 1
        position = 1

        while remaining:
            if not (x & position):
                result |= (remaining & 1) * position
                remaining >>= 1
            position <<= 1

        return result
