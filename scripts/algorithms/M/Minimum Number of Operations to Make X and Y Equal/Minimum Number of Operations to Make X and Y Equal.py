# Runtime: 4 ms (Top 93.75%) | Memory: 20.40 MB (Top 39.58%)

class Solution:

    def minimumOperationsToMakeEqual(self, x: int, y: int) -> int:

        @lru_cache(None)
        def dp(x: int, y: int) -> int:

            if y - x >= 0: return y - x                     # increment x to x = y
                                                            # (edge case)

            return min( x-y,                                # decrement x to x = y

                        dp(x// 5     , y) +  x % 5 +  1,    # decrement to mult of 5 (11)
                        dp(x//11     , y) +  x %11 +  1,    # and div by 5 (or 11) 

                        dp((x+ 5)// 5, y) -  x % 5 +  6,    # increment to mult of 5 (11)
                        dp((x+11)//11, y) -  x %11 + 12 )   # and div by 5 (or 11) 

        return dp(x,y)
