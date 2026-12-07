# Runtime: 0 ms (Top 100.00%) | Memory: 19.30 MB (Top 7.21%)

class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x):
        # Intuition: read every digit as a char and add it up
        s = str(x)
        sum = 0
        for c in s:
            sum += ord(c) - ord('0')
        return sum if x % sum == 0 else -1
