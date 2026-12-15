# Runtime: 117 ms (Top 15.66%) | Memory: 34.10 MB (Top 7.23%)

class Solution:
    def maximumPoints(self, enemyEnergies, currentEnergy):
        profit = 0
        enemyEnergies.sort()
        n = len(enemyEnergies)

        if enemyEnergies[0] > currentEnergy:
            return 0

        j = n - 1
        while j >= 0:
            if enemyEnergies[0] <= currentEnergy:
                profit += currentEnergy // enemyEnergies[0]
                currentEnergy %= enemyEnergies[0]
            else:
                currentEnergy += enemyEnergies[j]
                j -= 1

        return profit
