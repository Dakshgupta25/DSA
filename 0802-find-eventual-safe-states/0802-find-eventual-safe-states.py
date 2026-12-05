
class Solution(object):
    def eventualSafeNodes(self, adj):
        n=len(adj)
        visited=[0]*n
        path=[0]*n
        ans=[]

        def solve(node):
            if visited[node]:
                return not path[node]

            visited[node]=1
            path[node]=1

            for i in adj[node]:
                if not solve(i):
                    return False

            path[node]=0
            ans.append(node)
            return True

        for i in range(n):
            if not visited[i]:
                solve(i)
        ans.sort()
        return ans
