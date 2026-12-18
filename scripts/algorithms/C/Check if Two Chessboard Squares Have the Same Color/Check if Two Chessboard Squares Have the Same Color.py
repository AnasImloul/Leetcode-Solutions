# Runtime: 52 ms (Top 16.85%) | Memory: 19.20 MB (Top 53.85%)

class Solution:
    def checkTwoChessboards(self, c1: str, c2: str) -> bool:
        s1 = (ord(c1[0]) - ord('a')) + int(c1[1])
        s2 = (ord(c2[0]) - ord('a')) + int(c2[1])
        return s1 % 2 == s2 % 2
