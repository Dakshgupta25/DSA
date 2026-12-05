class Solution(object):
    def findOrder(self, n, pre):
        
        adj=[[] for i in range(n)]
        visited=[0]*n
        inorder=[0]*n
        res=[]

        for i,j in pre:
            adj[i].append(j)
            inorder[j]+=1
        
        queue=deque([])
        for i in range(n):
            if inorder[i]==0:
                queue.append(i)
                res.append(i)
        
        while queue:
            node=queue.popleft()
            visited[node]=1
            for i in adj[node]:
                inorder[i]-=1
                if inorder[i]==0:
                    queue.append(i)
                    res.append(i)
        if len(res)==n:
            return res[::-1]
        return []