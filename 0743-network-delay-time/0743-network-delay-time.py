class Solution(object):
    def networkDelayTime(self, times, n, k):
        """
        :type times: List[List[int]]
        :type n: int
        :type k: int
        :rtype: int
        """
        adj=[[] for i in range(n)]
        dist=[float("inf")]*(n)
        dist[k-1]=0


        for u,v,w in times:
            adj[u-1].append((v-1,w))
        
        heap=[(0,(k-1))]

        while heap:
            cost,node=heapq.heappop(heap)
            
            for v,w in adj[node]:
                if cost+w<dist[v]:
                    dist[v]=cost+w
                    heapq.heappush(heap,(cost+w,v))

        ans=max(dist)
        if ans==float("inf"):
            return -1
        return ans