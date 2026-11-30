# Runtime: 129 ms (Top 72.09%) | Memory: 19.30 MB (Top 44.19%)

class Solution:
    def findMaximumNumber(self, k: int, x: int) -> int:

        def bits(num, mod):
            p, q, r = num//mod, num%mod, mod//2
            return p * r + max(0, q - r + 1)

        def price(num):
            mx = 1 + num.bit_length()
            return sum(map(lambda y: bits(num, 1<<y),range(x, mx, x)))

        return bisect_right(range(0,k*(1<<x)),k, key = price) - 1
