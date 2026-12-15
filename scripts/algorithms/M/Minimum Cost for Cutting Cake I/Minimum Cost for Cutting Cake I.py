# Runtime: 1 ms (Top 70.42%) | Memory: 19.50 MB (Top 9.86%)

import heapq

class Solution:
    def minimumCost(self, m, n, horizontalCut, verticalCut):
        # Create a max-heap for cuts by negating the costs
        cuts = [(-cost, 'H') for cost in horizontalCut] + [(-cost, 'V') for cost in verticalCut]
        heapq.heapify(cuts)

        horizontal_pieces = 1
        vertical_pieces = 1

        total_cost = 0

        while cuts:
            cost, cut_type = heapq.heappop(cuts)
            cost = -cost  # Convert back to positive cost

            if cut_type == 'H':
                total_cost += cost * vertical_pieces
                horizontal_pieces += 1
            else:
                total_cost += cost * horizontal_pieces
                vertical_pieces += 1

        return total_cost
