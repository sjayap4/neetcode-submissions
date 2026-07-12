class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #we can use DFS:
        #need to have a visited set to store nodes visited
        #need to have a mapping of the neighbors
        #we need to track the previous node visited to ensure there is no cycle
        # a valid tree could also be a empty tree
        if not n:
            return True
        treeMap = {i:[] for i in range(n)}
        for node,neighbors in edges:
            treeMap[node].append(neighbors)
            treeMap[neighbors].append(node)
        visited = set()

        def dfs(nodes,prev):
            if nodes in visited:
                return False
            
            visited.add(nodes)

            for j in treeMap[nodes]:
                if j == prev:
                    continue
                if not dfs(j,nodes):
                    return False
            return True
        
        return dfs(0,-1) and n ==len(visited)



        