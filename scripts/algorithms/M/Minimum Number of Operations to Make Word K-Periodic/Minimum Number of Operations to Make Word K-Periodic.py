# Runtime: 63 ms (Top 80.00%) | Memory: 21.10 MB (Top 63.33%)

class Solution:
    def minimumOperationsToMakeKPeriodic(self, s: str, k: int) -> int:
        return (len(s) // k) - max(Counter(s[i : i + k] for i in range(0, len(s), k)).values())
