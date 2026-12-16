# Runtime: 3 ms (Top 15.44%) | Memory: 19.20 MB (Top 54.17%)

class Solution:
    def canAliceWin(self, nums):
        count1 = 0
        count2 = 0
        for num in nums:
            if num < 10:
                count1 += num
            else:
                count2 += num
        return count1 != count2
