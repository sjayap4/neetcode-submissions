class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS,COLS = len(heights), len(heights[0])
        pacific,atlantic = set(),set()
        res = []
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        def dfs(r,c,visited,prevHeight):
            if (r<0 or r>=ROWS or c<0 or c>=COLS or (r,c) in visited or heights[r][c]<prevHeight):
                return 
            visited.add((r,c))
            for rd,rc in directions:
                dfs(r+rd,c+rc,visited,heights[r][c])
        
        for col in range(COLS):
            dfs(0,col,pacific,heights[0][col])
            dfs(ROWS-1,col,atlantic,heights[ROWS-1][col])
        
        for row in range(ROWS):
            dfs(row,0,pacific,heights[row][0])
            dfs(row,COLS-1,atlantic,heights[row][COLS-1])
        
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pacific and (r,c) in atlantic:
                    res.append([r,c])
        
        return res

            
        