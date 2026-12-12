# Runtime: 6 ms (Top 92.80%) | Memory: 19.20 MB (Top 72.80%)

class Solution:
    def valueAfterKSeconds(self, n: int, k: int) -> int:

        return comb(k+n-1,n-1) %1_000_000_007
