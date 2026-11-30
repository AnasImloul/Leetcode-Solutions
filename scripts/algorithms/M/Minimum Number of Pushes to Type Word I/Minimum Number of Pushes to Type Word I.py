# Runtime: 0 ms (Top 100.00%) | Memory: 19.10 MB (Top 68.22%)

class Solution:
    def minimumPushes(self, A: str) -> int:
        q, r = divmod(len(A), 8)
        return ((q << 2) + r) * (q + 1)
