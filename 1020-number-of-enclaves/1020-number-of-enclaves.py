class Solution(object):
    def numEnclaves(self, grid):
        n,m=len(grid),len(grid[0])
        visited=[[0]*m for i in range(n)]
        res=0
        queue=deque([])
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    res+=1
                    if i==0 or i==n-1 or j==0 or j==m-1:
                        queue.append((i,j))
        dir=[[0,1],[0,-1],[1,0],[-1,0]]
        while queue:
            i,j=queue.popleft()
            if visited[i][j]:
                continue
            visited[i][j]=1
            res-=1
            for x,y in dir:
                if 0<=i+x<n and 0<=j+y<m and grid[i+x][j+y] and not visited[i+x][j+y]:
                    queue.append((i+x,j+y))

        return res