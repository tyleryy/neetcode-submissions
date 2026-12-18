class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        cnt = 0

        def sinkIsland(i, j):
            # graph DFS
            # for k in grid:
            #     print(k)
            # print()

            if i < 0 or j < 0 or j >= len(grid[0]) or i >= len(grid):
                return
            if grid[i][j] == "0":
                return
            
            grid[i][j] = "0"
            
            # if grid[i+1][j] == "1":
            sinkIsland(i+1, j)
            # if grid[i-1][j] == "1":
            sinkIsland(i-1, j)
            # if grid[i][j+1] == "1":
            sinkIsland(i, j+1)
            # if grid[i][j-1] == "1":
            sinkIsland(i, j-1)
            
        for i, _ in enumerate(grid):
            for j, _ in enumerate(grid[0]):
                # print(grid)
                if grid[i][j] == "1":
                    cnt += 1
                    sinkIsland(i, j)
        return cnt