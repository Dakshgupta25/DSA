class Solution(object):
    def numIslands(self, grid):

        n,m=len(grid),len(grid[0])
        visited=[[0]*m for i in range(n)]
        res=0

        dir=[(1,0),(-1,0),(0,1),(0,-1)]

        def dfs(i,j):
            if i<0 or j<0 or i>=n or j>=m or visited[i][j] or grid[i][j]=="0":
                return
            visited[i][j]=1
            for x,y in dir:
                dfs(i+x,j+y)
        
        for i in range(n):
            for j in range(m):
                if not visited[i][j] and grid[i][j]=="1":
                    dfs(i,j)
                    res+=1

        return res

            

            