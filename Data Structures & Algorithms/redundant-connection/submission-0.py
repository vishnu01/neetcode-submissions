class Solution:
    def findRedundantConnection(self, edges):
        n = len(edges)
        # Both arrays must be size (n + 1) to safely handle 1-indexed node numbers
        self.size = [1] * (n + 1) 
        self.parent = [i for i in range(n + 1)]
        
        for u, v in edges:
            if not self.union(u, v):
                return [u, v]
        return [-1, -1]

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]
    
    def union(self, u, v):
        rootu = self.find(u)
        rootv = self.find(v)
        
        if rootu != rootv:
            # Swapping ensures rootu always points to the larger component
            if self.size[rootu] < self.size[rootv]:
                rootu, rootv = rootv, rootu
                
            self.parent[rootv] = rootu
            self.size[rootu] = self.size[rootu] + self.size[rootv]
            return True
            
        # If they already share a root, this edge creates a cycle
        return False
