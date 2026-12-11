# Runtime: 1 ms (Top 75.96%) | Memory: 19.10 MB (Top 85.25%)

from collections import defaultdict

class Solution:
    def duplicateNumbersXOR(self, nums):
        freq = defaultdict(int)
        xor = 0
        for num in nums:
            freq[num] += 1
            if freq[num] == 2:
                xor ^= num
        return xor
