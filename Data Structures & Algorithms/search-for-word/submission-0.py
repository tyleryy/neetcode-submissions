class Solution:

    def exist(self, board: List[List[str]], word: str) -> bool:

        def backtrack(i, j, l):
            if i == len(board):
                return False
            if j == len(board[0]):
                return False
            if l == len(word):
                return True 
            if board[i][j] == "0":
                return False
            if board[i][j] == word[l]:
                temp = board[i][j]
                board[i][j] = "0"
                if backtrack(i + 1, j, l + 1):
                    return True
                if backtrack(i, j + 1, l + 1):
                    return True
                if backtrack(i - 1, j, l + 1):
                    return True
                if backtrack(i, j - 1, l + 1):
                    return True
                board[i][j] = temp
            return False
        
        for i, _ in enumerate(board):
            for j, _ in enumerate(board[i]):
                if board[i][j] == word[0]:
                    if backtrack(i, j, 0):
                        return True
        
        return False