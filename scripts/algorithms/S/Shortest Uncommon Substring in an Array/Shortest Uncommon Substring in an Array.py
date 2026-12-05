# Runtime: 212 ms (Top 26.95%) | Memory: 18.90 MB (Top 99.80%)

class Solution:
    def shortestSubstrings(self, arr: List[str]) -> List[str]:

        ans = [''] * len(arr)

        for i, s in enumerate(arr):

            subs = list(set(s[j:k] for j, k in 
                           combinations(range(len(s) + 1), 2)))

            subs.sort(key = lambda x: (len(x), x))

            for sub in subs:
                if all(i == j or sub not in ss for j, ss in enumerate(arr)):
                    ans[i] = sub
                    break

        return ans
