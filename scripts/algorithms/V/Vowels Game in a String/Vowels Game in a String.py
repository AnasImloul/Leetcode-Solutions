# Runtime: 19 ms (Top 73.89%) | Memory: 19.90 MB (Top 73.89%)

class Solution:
    def doesAliceWin(self, s: str) -> bool:
        for ch in s:
            if ch in 'aeiou':
                return True
        return False
