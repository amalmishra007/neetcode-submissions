class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in range(9):
            for c in range(9):
                val=board[r][c]
                if val==".":
                    continue

                #keeping row fixed
                for col in range(9):
                    if (col!=c) and board[r][col]==val:
                        return False
                #keeping col fixed
                for row in range(9):
                    if (row!=r) and board[row][c]==val:
                        return False
                #3*3 box
                box_s_r=(r//3)*3
                box_s_c=(c//3)*3
                for row in range(box_s_r,box_s_r+3):
                    for col in range(box_s_c,box_s_c+3):
                        if (col!=c or row!=r) and board[row][col]==val:
                            return False
        return True

        
