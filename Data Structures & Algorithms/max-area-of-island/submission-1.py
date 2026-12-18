class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        def dfs(i, j):
            if grid[i][j] == 0:
                return 0
            grid[i][j] = 0
            total = 1
            if i-1 >= 0:
                total += dfs(i-1, j)
            if i + 1 < len(grid):
                total += dfs(i+1, j)
            if j-1 >= 0:
                total += dfs(i, j-1)
            if j + 1 < len(grid[0]):
                total += dfs(i, j+1)

            return total

        currMax = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):

                if grid[i][j] == 1:
                    currMax = max(dfs(i,j), currMax)

        return currMax

