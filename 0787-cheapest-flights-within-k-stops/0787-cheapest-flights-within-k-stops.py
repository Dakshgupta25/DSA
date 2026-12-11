class Solution(object):
    def findCheapestPrice(self, n, flights, src, dst, k):
        if src==dst:
            return 0
        adj=[[] for i in range(n)]
        for i,j,w in flights:
            adj[i].append([j,w])
        dis=[float("inf")]*n
        dis[src]=0
        heap=[(0,src,0)]
        while heap:
            cost,node,kk=heapq.heappop(heap)
            if kk>=k:
                continue
            for j,w in adj[node]:
                if (cost+w) <=dis[j]:
                    dis[j]=cost+w
                    heapq.heappush(heap,(cost+w,j,kk+1))
        if dis[dst]==float("inf"):
            return -1
        return dis[dst]

import heapq

class Solution(object):
    def findCheapestPrice(self, n, flights, src, dst, k):
        if src==dst:
            return 0

        adj=[[] for i in range(n)]

        for i,j,w in flights:
            adj[i].append([j,w])

        dis=[[float("inf")]*(k+2) for i in range(n)]
        dis[src][0]=0

        heap=[(0,src,0)]

        while heap:
            cost,node,kk=heapq.heappop(heap)

            if node==dst:
                return cost

            if kk==k+1:
                continue

            for j,w in adj[node]:
                if cost+w < dis[j][kk+1]:
                    dis[j][kk+1]=cost+w
                    heapq.heappush(heap,(cost+w,j,kk+1))

        return -1
