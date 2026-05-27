class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = {i: set() for i in range(9)}
        squares = { (r, c): set() for r in range(3) for c in range(3) }
        
        for row in range(9):
            rowDict = set()
            for pos in range(9):
                boxArea = row//3, pos//3
                
                if board[row][pos] == ".":
                    continue
                
                if board[row][pos] in rowDict:
                    return False
                
                if board[row][pos] in cols[pos]:
                    return False
                
                if board[row][pos] in squares[boxArea]:
                    return False

                rowDict.add(board[row][pos])
                cols[pos].add(board[row][pos])
                squares[boxArea].add(board[row][pos])
        
        return True

