# Runtime: 129 ms (Top 5.36%) | Memory: 26.20 MB (Top 5.36%)

class Solution:
    def maxOperations(self, s: str) -> int:
        pref = list(accumulate(int(c) for c in s))
        return sum({pref[i] for i, c in enumerate(s) if c == '0'})
