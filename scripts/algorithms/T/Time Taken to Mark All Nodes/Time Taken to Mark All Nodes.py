# Runtime: 1069 ms (Top 18.75%) | Memory: 146.80 MB (Top 41.67%)

class Solution:
    def timeTaken(self, edges: List[List[int]]) -> List[int]:
        n = len(edges) + 1
        dp = [[0, 0] for _ in range(n)]
        graph = collections.defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def dfs1(node: int = 0, parent: int = -1) -> int:
            for next_node in graph[node]:
                if next_node == parent: continue
                add = 2 if next_node % 2 == 0 else 1
                v = dfs1(next_node, node)
                if v + add >= dp[node][0]: dp[node][0], dp[node][1] = v + add, dp[node][0]
                elif v + add > dp[node][1]: dp[node][1] = v + add

            return dp[node][0]

        def dfs2(node: int = 0, parent: int = -1) -> None:
            if parent != -1:
                parent_to_node_add = 2 if node % 2 == 0 else 1
                node_to_parent_add = 2 if parent % 2 == 0 else 1
                if dp[parent][0] == dp[node][0] + parent_to_node_add: 
                    parent_max_time_taken = dp[parent][1] + node_to_parent_add
                else: parent_max_time_taken = dp[parent][0] + node_to_parent_add
                if parent_max_time_taken >= dp[node][0]: 
                    dp[node][0], dp[node][1] = parent_max_time_taken, dp[node][0]
                elif parent_max_time_taken > dp[node][1]:
                    dp[node][1] = parent_max_time_taken

            for next_node in graph[node]:
                if next_node == parent: continue
                dfs2(next_node, node)

        dfs1()
        dfs2()
        return [x[0] for x in dp]
