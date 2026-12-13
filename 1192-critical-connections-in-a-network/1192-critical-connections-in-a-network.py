
class Solution(object):
    def criticalConnections(self, n, connections):

        adj = [[] for _ in range(n)]

        for u, v in connections:
            adj[u].append(v)
            adj[v].append(u)

        tin = [-1] * n
        low = [-1] * n

        self.timer = 0
        ans = []

        def dfs(node, parent):

            tin[node] = low[node] = self.timer
            self.timer += 1

            for nei in adj[node]:

                # Ignore the edge back to parent
                if nei == parent:
                    continue

                # If neighbour is not visited
                if tin[nei] == -1:

                    dfs(nei, node)

                    # Update low value
                    low[node] = min(low[node], low[nei])

                    # Check bridge condition
                    if low[nei] > tin[node]:
                        ans.append([node, nei])

                else:
                    # Back edge
                    low[node] = min(low[node], tin[nei])

        for i in range(n):
            if tin[i] == -1:
                dfs(i, -1)

        return ans
