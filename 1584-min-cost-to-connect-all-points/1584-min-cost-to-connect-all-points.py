
import heapq

class Solution(object):
    def minCostConnectPoints(self, points):

        n = len(points)

        visited = [False] * n
        heap = [(0, 0)]

        ans = 0
        count = 0

        while heap and count < n:
            cost, node = heapq.heappop(heap)

            if visited[node]:
                continue

            visited[node] = True
            ans += cost
            count += 1

            x1, y1 = points[node]

            for i in range(n):
                if not visited[i]:
                    x2, y2 = points[i]

                    dist = abs(x1-x2) + abs(y1-y2)

                    heapq.heappush(heap, (dist, i))

        return ans
