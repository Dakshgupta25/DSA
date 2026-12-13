
class Solution(object):
    def findTheCity(self, n, edges, distanceThreshold):

        dist = [[float("inf")] * n for i in range(n)]

        # Distance from a node to itself is 0
        for i in range(n):
            dist[i][i] = 0

        # Create initial distance matrix
        for u, v, w in edges:
            dist[u][v] = w
            dist[v][u] = w

        # Floyd-Warshall Algorithm
        for via in range(n):
            for i in range(n):
                for j in range(n):

                    if dist[i][j] > dist[i][via] + dist[via][j]:
                        dist[i][j] = dist[i][via] + dist[via][j]

        # Find city with minimum reachable neighbours
        min_count = float("inf")
        ans = -1

        for i in range(n):
            count = 0

            for j in range(n):
                if i != j and dist[i][j] <= distanceThreshold:
                    count += 1

            if count <= min_count:
                min_count = count
                ans = i

        return ans
