
class Solution(object):
    def minimumEffortPath(self, heights):
        n,m=len(heights),len(heights[0])

        dis=[[float('inf')]*m for i in range(n)]
        dis[0][0]=0
        heap=[]
        heapq.heappush(heap,(0,0,0))

        di=[[1,0],[0,1],[-1,0],[0,-1]]
        
        while heap:
            eff,i,j=heapq.heappop(heap)

            for x,y in di:
                xi,yj=x+i,y+j


                if xi<0 or yj<0 or xi>=n or yj>=m:
                    continue
                
                cur= max(abs(heights[xi][yj]-heights[i][j]),eff)
                if cur<dis[xi][yj]:
                    dis[xi][yj]=cur
                    heapq.heappush(heap,(cur,xi,yj))
        return dis[n-1][m-1]

        

                

