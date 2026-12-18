# Runtime: 1 ms (Top 64.41%) | Memory: 19.30 MB (Top 15.32%)

class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:

        mp = lambda x: str(x).rjust(4,"0")
        num1, num2, num3 = list(map(mp,(num1, num2, num3)))

        s = ''.join(min(num1[i], num2[i], num3[i]) for i in range(4))

        return int(s)
