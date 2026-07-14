class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowSet, colSet, gridSet = set(), set(), set()

        for r in range (0, 9):
            for c in range(0, 9):

                if board[r][c]!= ".":
                    dig = int(board[r][c])
                    row = (r, dig)
                    col = (c, dig)
                    grid = (r // 3, c // 3,dig)

                    if row in rowSet or col in colSet or grid in gridSet:
                        return False

                    else:
                        rowSet.add(row)
                        colSet.add(col)
                        gridSet.add(grid)
                    
        return True
