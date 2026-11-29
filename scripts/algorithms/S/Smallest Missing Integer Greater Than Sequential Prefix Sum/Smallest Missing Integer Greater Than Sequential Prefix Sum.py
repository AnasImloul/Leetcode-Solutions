# Runtime: 0 ms (Top 100.00%) | Memory: 19.00 MB (Top 86.75%)

class Solution:
    def missingInteger(self, A: list[int]) -> int:
        n = len(A)
        seen = set(A)
        sum = A[0]

        for i in range(1, n):
            if A[i] == A[i - 1] + 1:
                sum += A[i]
            else:
                break

        while sum in seen:
            sum += 1

        return sum
