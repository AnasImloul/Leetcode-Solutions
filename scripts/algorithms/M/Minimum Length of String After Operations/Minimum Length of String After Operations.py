# Runtime: 135 ms (Top 77.06%) | Memory: 20.70 MB (Top 78.79%)

class Solution:
    def minimumLength(self, s: str) -> int:
        return sum(1 if x % 2 else 2 for x in Counter(s).values())
