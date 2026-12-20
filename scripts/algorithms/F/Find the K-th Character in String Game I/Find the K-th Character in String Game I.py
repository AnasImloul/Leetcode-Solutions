# Runtime: 0 ms (Top 100.00%) | Memory: 19.20 MB (Top 34.14%)

class Solution:
    def kthCharacter(self, k: int) -> str:
        return chr(97+(k-1).bit_count())
