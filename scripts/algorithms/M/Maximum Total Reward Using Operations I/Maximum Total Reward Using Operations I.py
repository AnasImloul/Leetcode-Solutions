# Runtime: 713 ms (Top 40.26%) | Memory: 20.00 MB (Top 23.38%)

class Solution:
    def maxTotalReward(self, rewardValues: List[int]) -> int:
        rewardValues.sort()  
        ans = {0}  
        for r in rewardValues:
            new_rewards = set()
            for x in ans:
                if r > x:
                    new_rewards.add(x + r)
            ans.update(new_rewards)

        return max(ans)
