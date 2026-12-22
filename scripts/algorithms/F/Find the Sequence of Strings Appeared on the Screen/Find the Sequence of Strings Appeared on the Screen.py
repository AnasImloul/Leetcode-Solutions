# Runtime: 13 ms (Top 78.36%) | Memory: 28.40 MB (Top 21.64%)

class Solution:
    def stringSequence(self, t: str) -> List[str]:
        return [t[:i] + chr(a) for i, ch in enumerate(t) for a in range(ord("a"), ord(ch) + 1)]
