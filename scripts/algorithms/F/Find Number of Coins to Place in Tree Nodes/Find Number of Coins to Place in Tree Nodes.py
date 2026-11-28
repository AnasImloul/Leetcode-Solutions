# Runtime: 388 ms (Top 36.96%) | Memory: 38.40 MB (Top 58.70%)

class X:
    def __init__(self, val: int):
        '''constructor with one cost value (or one tree node)'''

        # number of nodes in subtree
        self.numNodes = 1

        # posMax: [maximum, second maximum, third maximum]
        # negMin: [minimum, second minimum]
        self.posMax, self.negMin = [], []
        self.posMax.append(val) if val > 0 else self.negMin.append(val)

    def update(self, x: X):
        '''update current node with child's information'''

        # add child's nodes
        self.numNodes += x.numNodes

        # add child's maximum(s) and minimum(s)
        # sort them and select top 3 maximum and top 2 minimum
        self.posMax = sorted(self.posMax + x.posMax, reverse=True)[:3]
        self.negMin = sorted(self.negMin + x.negMin)[:2]

    def product(self) -> int:
        '''maximum product of subtree'''

        # case 1
        if self.numNodes < 3:
            return 1
        # case 2
        result = 0
        # choice 1 (all positive)
        if len(self.posMax) == 3:
            result = self.posMax[0] * self.posMax[1] * self.posMax[2]
        # choice 2 (2 negative 1 positive)
        if len(self.negMin) == 2 and self.posMax:
            result = max(result, self.negMin[0] * self.negMin[1] * self.posMax[0])
        return result


class Solution:
    def fillCoins(self, graph: List[List[int]], cost: List[int], curr: int, prev: int, coins: List[int]) -> X:
        '''
        Depth-First Search on tree
        fills coins array
        '''

        # maintain information of current subtree
        x = X(cost[curr])
        for next in graph[curr]:
            # avoid calling function back to parent
            if next != prev:
                # fillCoins() returns information of child's subtree
                # update current subtree with child's information
                x.update(self.fillCoins(graph, cost, next, curr, coins))

        # once information of current subtree is completed
        # calculate maximum product
        coins[curr] = x.product()

        # return information to parent
        return x

    def placedCoins(self, edges: List[List[int]], cost: List[int]) -> List[int]:
        n = len(cost)
        # make tree in adjacency list form
        graph = [[] for _ in range(n)]
        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])
        coins = [0] * n
        # call DFS and fill coins array
        self.fillCoins(graph, cost, 0, -1, coins)
        return coins
