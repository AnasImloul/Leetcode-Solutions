# Runtime: 0 ms (Top 100.00%) | Memory: 19.00 MB (Top 75.27%)

class Solution:
    def canAliceWin(self, n: int) -> bool:
        return (0x61F03F807FC00 >> n & 1) == 1
