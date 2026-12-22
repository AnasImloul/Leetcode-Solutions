# Runtime: 2 ms (Top 68.73%) | Memory: 19.20 MB (Top 67.95%)

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f = sorted(Counter(s).values())
        remove = max(0, len(f) - k)
        return sum(f[:remove])
