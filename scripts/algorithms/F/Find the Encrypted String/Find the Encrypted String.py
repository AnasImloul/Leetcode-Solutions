# Runtime: 0 ms (Top 100.00%) | Memory: 19.30 MB (Top 26.04%)

class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        encrypted_string = ""
        n = len(s)
        for i in range(n):
            j = (i + k) % n
            encrypted_string += s[j]
        return encrypted_string
