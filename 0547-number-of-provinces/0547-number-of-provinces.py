class Solution(object):
    def findCircleNum(self, isConnected):
        n = len(isConnected)
        visited = [0] * n
        res = 0

        def dfs(node):
            visited[node] = 1

            for i in range(n):
                if isConnected[node][i] == 1 and not visited[i]:
                    dfs(i)

        for i in range(n):
            if not visited[i]:
                dfs(i)
                res += 1

        return res