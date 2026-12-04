class Solution(object):
    def numEnclaves(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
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
        
        while queue:
            i,j=queue.popleft()
            if i<0 or j<0 or i>=n or j>=m or visited[i][j] or not grid[i][j]:
                continue
            visited[i][j]=1
            res-=1
            queue.append([i+1,j])
            queue.append([i-1,j])
            queue.append([i,j-1])
            queue.append([i,j+1])
        return res