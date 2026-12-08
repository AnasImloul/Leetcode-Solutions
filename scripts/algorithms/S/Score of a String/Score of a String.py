# Runtime: 1 ms (Top 65.23%) | Memory: 18.90 MB (Top 98.77%)

class Solution:
    def scoreOfString(self, s: str) -> int:
        score = 0
        for i in range(len(s) - 1):
            score += abs(ord(s[i]) - ord(s[i + 1]))
        return score
