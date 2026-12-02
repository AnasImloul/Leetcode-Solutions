# Runtime: 651 ms (Top 78.95%) | Memory: 63.40 MB (Top 34.21%)

class Solution:
    def minimumTimeToInitialState(self, word: str, k: int) -> int:
        def lsp(s):
            n = len(s)
            lsp = [0] * n
            for i in range(1, n):
                j = i - 1
                while j > 0 and s[i] != s[lsp[j]]:
                    j = lsp[j] - 1
                if s[i] == s[lsp[j]]:
                    lsp[i] = lsp[j] + 1
            return lsp

        n = len(word)

        lsp_list = lsp(word)

        l = lsp_list[-1]
        while l > 0 and (n - l) % k:
            l = lsp_list[l - 1]

        return ceil((n - l) / k)
