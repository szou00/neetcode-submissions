class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # use Kruskal's
        # this is a minimum spanning tree problem, bc MST:
        # connects every vertex
        # has the minimum possible edge weight

        edges = [] 

        # generate all possible edges
        for i in range(len(points)):
            for j in range(i+1, len(points)):
                x1, y1 = points[i]
                x2, y2 = points[j]

                distance = abs(x1 - x2) + abs(y1 - y2)
                edges.append((distance, i, j))

        edges.sort()

        # define union-find 
        parent = list(range(len(points)))

        def find(x):
            if parent[x] != x:
                return find(parent[x])
            return x

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return False

            parent[rootY] = rootX
            return True

        # build MST
        total_cost = 0
        edges_used = 0

        for cost, u, v in edges:
            if union(u, v):
                total_cost += cost
                edges_used += 1

                if edges_used == len(points) - 1:
                    break

        return total_cost

                