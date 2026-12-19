# Runtime: 1 ms (Top 40.81%) | Memory: 19.40 MB (Top 17.49%)

class Solution:
    def convertDateToBinary(self, date):
        s = ""
        dates = date.split('-')
        length = len(dates)
        for i in range(length):
            inte = bin(int(dates[i]))[2:]
            s += str(inte)
            if i != length-1:
                s += '-'
        return s
