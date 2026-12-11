# Runtime: 303 ms (Top 40.65%) | Memory: 27.50 MB (Top 43.90%)

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        pre = [m + 1] * (n + 1)
        suf = [-1] * (n + 1)

        pre[0] = 0
        k = 0
        for j in range(m):
            if k < n and t[j] == s[k]:
                k += 1
                pre[k] = j + 1

        suf[n] = m
        k = n
        for j in range(m - 1, -1, -1):
            if k > 0 and t[j] == s[k - 1]:
                k -= 1
                suf[k] = j

        return any(pre[p] < suf[p + 1] for p in range(n))
