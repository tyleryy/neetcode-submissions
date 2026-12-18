class Solution:

    def exist(self, board: List[List[str]], word: str) -> bool:

        def backtrack(i, j, l):
            if l == len(word): # success cond.
                return True 
            # bounds
            if i == len(board) or i < 0:
                return False
            if j == len(board[0]) or j < 0:
                return False

            if board[i][j] == word[l]:
                temp = board[i][j]
                board[i][j] = "0" # mark as visited
                # check surrounding
                if backtrack(i + 1, j, l + 1):
                    return True
                if backtrack(i, j + 1, l + 1):
                    return True
                if backtrack(i - 1, j, l + 1):
                    return True
                if backtrack(i, j - 1, l + 1):
                    return True
                board[i][j] = temp # replace on backtrack
            return False
        
        for i, _ in enumerate(board):
            for j, _ in enumerate(board[i]):
                if board[i][j] == word[0]:
                    if backtrack(i, j, 0): # backtrack on first letter match
                        return True
        
        return False