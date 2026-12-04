# Runtime: 1 ms (Top 41.21%) | Memory: 19.10 MB (Top 61.15%)

class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        az=sum(apple)
        for i, x in enumerate(sorted(capacity, reverse=True)):
            az-=x
            if az<=0: return i+1
        return -1
