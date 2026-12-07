class Solution(object):
    def shortestPathBinaryMatrix(self, grid):
        n = len(grid)
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1
        dis = [[float("inf")]*n for i in range(n)]
        dire = [[-1,-1],[-1,1],[-1,0],[0,-1],
                [0,1],[1,-1],[1,0],[1,1]]
        heap = []
        heapq.heappush(heap, (1, (0,0)))
        dis[0][0] = 1
        while heap:
            dist, loc = heapq.heappop(heap)
            if dist > dis[loc[0]][loc[1]]:
                continue
            if loc == (n-1, n-1):
                return dist
            for i,j in dire:
                ni, mj = i+loc[0], j+loc[1]
                if ni<0 or ni>=n or mj<0 or mj>=n or grid[ni][mj] == 1:
                    continue
                if dis[ni][mj] > dist+1:
                    dis[ni][mj] = dist+1
                    heapq.heappush(heap, (dist+1, (ni,mj)))
        return -1
