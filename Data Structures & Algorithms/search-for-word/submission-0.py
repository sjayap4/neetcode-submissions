class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows,cols = len(board), len(board[0])
        visited = set()

        def dfs(r,c,i):
            if i == len(word):
                return True #found the word

            if (min(r,c)<0 or r>=rows or c>=cols or word[i]!=board[r][c] or (r,c) in visited):
                return False #wrong paths

            visited.add((r,c))
            res = dfs(r+1,c,i+1) or dfs(r,c+1,i+1) or dfs(r-1,c,i+1) or dfs(r,c-1,i+1)
            visited.remove((r,c))
            return res

        for row in range(rows):
            for col in range(cols):
                if dfs(row,col,0):
                    return True
        
        return False
        