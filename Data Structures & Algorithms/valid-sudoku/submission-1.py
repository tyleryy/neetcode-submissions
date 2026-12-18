class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # set of rows, cols, boxes for checking for dups
        cols = [set() for _ in range(9)]
        rows = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        
        for row in range(len(board)):
            for col in range(len(board[row])):

                if board[row][col] != '.':
                    # check cols
                    if board[row][col] in cols[col]:
                        return False
                    else:
                        cols[col].add(board[row][col])

                    # check rows
                    if board[row][col] in rows[row]:
                        return False
                    else:
                        rows[row].add(board[row][col])

                    # check boxes
                    box_num = (row // 3) * 3 + col // 3

                    if board[row][col] in boxes[box_num]:
                        return False
                    else:
                        boxes[box_num].add(board[row][col])
                    
        return True
