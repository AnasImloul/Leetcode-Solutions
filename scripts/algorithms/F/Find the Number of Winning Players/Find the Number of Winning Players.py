# Runtime: 7 ms (Top 51.30%) | Memory: 19.30 MB (Top 33.77%)

class Solution:
    def winningPlayerCount(self, n: int, pick: List[List[int]]) -> int:

        ctr = Counter(map(tuple,pick))

        return len({player for (player,_), count in ctr.items() if count > player})
