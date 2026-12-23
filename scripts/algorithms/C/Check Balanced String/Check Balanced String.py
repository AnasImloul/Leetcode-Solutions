# Runtime: 1 ms (Top 84.82%) | Memory: 19.10 MB (Top 52.33%)

class Solution:
    def isBalanced(self, num: str) -> bool:

        num = list(map(int, num))

        return sum(num[0:len(num):2]) == sum(num[1:len(num):2])
