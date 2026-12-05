class Solution(object):
    def isBipartite(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: bool
        """
        n=len(graph)
        visited=[0]*n
        color=[0]*n

        def solve(node,c):
            if visited[node]:
                if c==color[node]:
                    return True
                else:
                    return False
            color[node]=c
            if c==1:
                c=2
            else:
                c=1
            visited[node]=1
            ans=True
            for i in graph[node]:
                ans &=solve(i,c)
            return ans
        ans=True
        for i in range(n):
            if not visited[i]:
                ans &=solve(i,1)
        return ans
        
        