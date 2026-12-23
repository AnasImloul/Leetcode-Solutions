# Runtime: 237 ms (Top 95.45%) | Memory: 30.60 MB (Top 81.82%)

class Solution:

    def sumOfGoodSubsequences(self, nums: List[int]) -> int:

        arr_len, mod_ = max(nums) + 2, 1_000_000_007                    #<- 1)
        cnt, good = [0] * arr_len, [0] * arr_len

        for num in nums:

            change = (1 + cnt[num - 1] + cnt[num + 1]) %mod_            #<- 2) 
            cnt[num]+= change

            good[num]+= good[num - 1] + good[num + 1] + num * change    #<- )
            good[num]%= mod_

        return sum(good) %mod_
