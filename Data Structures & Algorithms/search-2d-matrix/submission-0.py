class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        i = 0
        j = (len(matrix) * len(matrix[0])) - 1 # rows * cols

        while i <= j:

            mid = i + ((j-i) // 2)

            colNum = mid % len(matrix[0])
            rowNum = mid // len(matrix[0])

            if matrix[rowNum][colNum] < target:
                i = mid + 1
            elif matrix[rowNum][colNum] > target:
                j = mid - 1
            else:
                return True
        return False