# Runtime: 1 ms (Top 58.50%) | Memory: 19.20 MB (Top 19.66%)

class Solution:
    def stableMountains(self, height: List[int], threshold: int) -> List[int]:

        ans = []

        for i, (prv, mtn) in enumerate(pairwise(height)):
            if prv > threshold: ans.append(i+1)

        return ans
