

class Solution(object):
    def canFinish(self, n, pre):
        adj=[[] for i in range(n)]
        for i,j in pre:
            adj[i].append(j)

        visited=[0]*n
        path=[0]*n

        def solve(node):
            if visited[node]:
                return not path[node]

            visited[node]=1
            path[node]=1

            for i in adj[node]:
                if not solve(i):
                    return False

            path[node]=0
            return True

        for i in range(n):
            if not visited[i]:
                if not solve(i):
                    return False

        return True
