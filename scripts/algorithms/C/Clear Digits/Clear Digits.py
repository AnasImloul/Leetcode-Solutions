# Runtime: 0 ms (Top 100.00%) | Memory: 19.40 MB (Top 15.13%)

class Solution:
    def clearDigits(self, s: str) -> str:
        stack = []
        for c in s:
            if c.isdigit():
                if stack:
                    stack.pop()
            else:
                stack.append(c)
        return "".join(stack)
