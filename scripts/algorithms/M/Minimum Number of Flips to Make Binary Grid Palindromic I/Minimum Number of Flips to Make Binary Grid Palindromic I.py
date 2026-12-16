# Runtime: 148 ms (Top 55.29%) | Memory: 55.00 MB (Top 31.76%)

class Solution:
    def minFlips(self, grid: List[List[int]]) -> int:

        m, n  = len(grid)//2, len(grid[0])//2
        row_ans, col_ans = 0, 0


        row_ans= sum(row[i]^row[~i] for i in range(n) for row in grid)

        grid = zip(*grid)

        for row in grid:
            for i in range(m):
                col_ans+= row[i]^row[~i]    

        return min(row_ans, col_ans)
