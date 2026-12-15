# Runtime: 836 ms (Top 92.31%) | Memory: 30.40 MB (Top 13.85%)

class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:

        def count(arr: list, res = 0)-> int:                    # <-- 1)

            d = defaultdict(int)

            for num in arr:
                tmp = defaultdict(int)
                for and_ in d:
                    tmp[and_ & num]+= d[and_]

                tmp[num]+= 1
                d = tmp
                res+= d[k]

            return res


        grps = [list(g) for key,g in groupby(nums,              # <-- 2)
                              lambda x: x &k == k) if key]

        return sum(map(count,grps))                             # <-- 3)
