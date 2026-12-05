# Runtime: 102 ms (Top 5.23%) | Memory: 18.90 MB (Top 96.22%)

class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:

        return sum(int(max(n)*len(n)) for n in map(str,nums))
