# Runtime: 7088 ms (Top 13.00%) | Memory: 19.10 MB (Top 71.00%)

class Solution:
    def countOfPairs(self, n, x, y):
        grid = [[1000] * (n + 1) for _ in range(n + 1)]

        for j in range(1, n):
            grid[j][j+1] = 1
            grid[j+1][j] = 1
        grid[x][y] = 1
        grid[y][x] = 1

        for k in range(1, n + 1):
            for i in range(1, n + 1):
                for j in range(1, n + 1):
                    grid[i][j] = min(grid[i][j], grid[i][k] + grid[k][j])

        result = [0] * n
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if i != j:
                    val = grid[i][j]
                    result[val - 1] += 1

        return result
