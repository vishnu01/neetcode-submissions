class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        res=0
        self.visited = [False]*len(isConnected)
        for i in range(len(isConnected)):
            if not self.visited[i]:
                res+=1
                self.dfs(i,isConnected)
        return res

    def dfs(self,n,isConnected):
        self.visited[n]=True
        # iterate over all the nodes that are present
        for i in range(len(isConnected)):
            # for the neighbor nodes node "n" to i relation would be 1 in given matrix
            if not self.visited[i] and isConnected[n][i]==1:
                self.dfs(i,isConnected)
                