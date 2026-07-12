class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = 9
        row_set = [set() for _ in range(n)]
        col_set = [set() for _ in range(n)]
        box_set = [set() for _ in range(n)]
        for row in range(n):
            for col in range(n):
                val = board[row][col]
                if val == ".":
                    continue
                index_board = (row//3)*3+(col//3)
                if val in row_set[row] or val in col_set[col] or val in box_set[index_board]:
                    return False
                
                row_set[row].add(val)
                col_set[col].add(val)
                box_set[index_board].add(val)
        return True

        
        