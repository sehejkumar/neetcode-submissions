class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowsSeen = defaultdict(set)
        colsSeen = defaultdict(set)
        squareSeen = defaultdict(set) #key: row//3, col//3

        for currRow in range(9):
            for currCol in range(9):
                if board[currRow][currCol] == ".":
                    continue
                if(board[currRow][currCol] in rowsSeen[currRow] or
                board[currRow][currCol] in colsSeen[currCol] or
                board[currRow][currCol] in squareSeen[(currRow//3, currCol//3)]):
                    return False
                rowsSeen[currRow].add(board[currRow][currCol])
                colsSeen[currCol].add(board[currRow][currCol])
                squareSeen[(currRow//3, currCol//3)].add(board[currRow][currCol])
        return True
