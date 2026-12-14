class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        islands = 0
        def dfs(r, c):
            if 0 > r or r > rows-1 or 0 > c or c > cols-1 or grid[r][c] == "0":
                return
            grid[r][c] = "0"
            directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
            for r_dir, c_dir in directions:
                dfs(r + r_dir, c + c_dir)

        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dfs(r, c)
                    islands += 1
        return islands



        