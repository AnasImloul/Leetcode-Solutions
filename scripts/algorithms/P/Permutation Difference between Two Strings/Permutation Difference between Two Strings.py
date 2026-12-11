# Runtime: 1 ms (Top 84.60%) | Memory: 19.10 MB (Top 82.14%)

class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        mp = {}
        for i in range(len(t)):
            mp[t[i]] = i
        res = 0
        for i in range(len(s)):
            res += abs(i - mp[s[i]])
        return res
