class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        row, col = len(heights), len(heights[0])
        self.parent = [i for i in range(row*col)]
        self.rank = [0] * (row*col)
        # Guard condition for 1x1 grid edge case
        if row == 1 and col == 1: return 0
        edges = []
        for i in range(row):
            for j in range(col):
                if j + 1 < col:
                    #right step
                    edges.append((i * col + j, i * col + (j + 1), abs(heights[i][j] - heights[i][j + 1])))
                if i + 1 < row:
                    #bottom step
                    edges.append((i * col + j, (i + 1) * col + j, abs(heights[i][j] - heights[i + 1][j])))
        edges.sort(key=lambda x: x[2])
        for x, y, diff in edges:
            self.union(x, y)
            if self.find(0) == self.find(row * col - 1):
                return diff
        return 0

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            if self.rank[rootX] > self.rank[rootY]:
                self.parent[rootY] = rootX
            elif self.rank[rootX] < self.rank[rootY]:
                self.parent[rootX] = rootY
            else:
                self.parent[rootY] = rootX
                self.rank[rootX] += 1
