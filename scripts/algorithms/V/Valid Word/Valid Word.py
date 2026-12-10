# Runtime: 2 ms (Top 15.79%) | Memory: 19.20 MB (Top 45.07%)

class Solution:
    def isValid(self, word: str) -> bool:
        regex = r"(?i)(?=^.*[b-df-hj-np-tv-z])(?=.*[aieou])^[a-z0-9]{3,}$"
        return re.search(regex, word) is not None
