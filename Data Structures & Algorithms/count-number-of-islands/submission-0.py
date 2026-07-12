class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        numIslands = 0
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        ROWS = len(grid)
        COLS = len(grid[0])

        def set_island_zeroes(grid,row,col):
            if (0<=row<ROWS) and (0<=col<COLS) and grid[row][col]=="1":
                grid[row][col] = "0"
            
                for rd,cd in directions:
                    set_island_zeroes(grid,row+rd,col+cd)


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    numIslands+=1
                    set_island_zeroes(grid,r,c)
        
        return numIslands
                
        