class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        visited = set()
        res = 0
        self.count = 0

        def dfs(r, c):
            if (not (0 <= r < ROWS) or
                not (0 <= c < COLS) or
                (r, c) in visited or
                grid[r][c] == 0):
                return

            visited.add((r, c))
            self.count += 1
            for dr, dc in directions:
                dfs(r+dr, c+dc)
            return
            

        for r in range(ROWS):
            for c in range(COLS):
                char = grid[r][c]
                if char == 1 and (r, c) not in visited:
                    self.count = 0
                    dfs(r, c)
                    res = max(res, self.count)
        return res
        