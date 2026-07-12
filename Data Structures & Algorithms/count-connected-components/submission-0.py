class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #create a mapping of all the edges and nodes
        #have a set to track all the visited nodes 
        #use dfs algo to go through the entire graph and return connected graphs
        graphMap = {i:[] for i in range(n)}
        for nde,edg in edges:
            graphMap[nde].append(edg)
            graphMap[edg].append(nde)
        visited = set()
        connections = 0

        def dfs(node):
            visited.add(node)
            for nei in graphMap[node]:
                if nei not in visited:
                    dfs(nei)
                    
        
        for i in range(n):
            if i not in visited:
                dfs(i)
                connections+=1

        return connections

            

        