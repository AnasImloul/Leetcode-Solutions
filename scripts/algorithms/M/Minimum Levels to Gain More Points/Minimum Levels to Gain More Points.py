# Runtime: 71 ms (Top 95.12%) | Memory: 25.40 MB (Top 45.53%)

class Solution:
    def minimumLevels(self, possible: List[int]) -> int:

        possible = [x + x -1 for x in possible]
        win, score = sum(possible)//2, 0

        for i in range(len(possible)-1):
            score+= possible[i]
            if score > win: return i+1

        return -1
