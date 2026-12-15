# Runtime: 65 ms (Top 29.77%) | Memory: 19.30 MB (Top 20.61%)

class Solution:
    def numberOfAlternatingGroups(self, colors: List[int]) -> int:
        res = 0
        n = len(colors)
        for i in range(n):
            pre = colors[i]
            cur = colors[(i + 1) % n]
            nxt = colors[(i + 2) % n]
            if pre != cur and cur != nxt:
                res += 1
        return res
