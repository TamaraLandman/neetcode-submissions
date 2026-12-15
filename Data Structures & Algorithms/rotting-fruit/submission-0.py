class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = collections.deque()
        fresh = 0
        time = 0
        directions = [[0, 1], [1, 0], [-1, 0], [0, -1]]
        # count the fresh oranges and add rotten orange pos to queue

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    fresh += 1
                elif grid[row][col] == 2:
                    queue.append((row, col))
        
        # now for BFS
        while queue and fresh > 0:

            for i in range(len(queue)):
                r, c = queue.popleft()
                # look in all directions
                for dr, dc in directions:
                    if (dr+r in range(len(grid))
                        and c+dc in range(len(grid[0]))
                        and grid[r + dr][c + dc] == 1
                    ):
                        grid[r + dr][c + dc] = 2
                        fresh -= 1
                        queue.append((r+dr, c+dc))
            time += 1
        
        return time if fresh == 0 else -1




