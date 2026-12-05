# Runtime: 76 ms (Top 3.21%) | Memory: 19.00 MB (Top 96.65%)

class Solution:
    def isValid(self, string: str) -> bool:
         while True:
            if '()' in string:
                string = string.replace('()', '')
            elif '{}' in string:
                string = string.replace('{}', '')
            elif '[]' in string:
                string = string.replace('[]', '')

            else:
                return not string
