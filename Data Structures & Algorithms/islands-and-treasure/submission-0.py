class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
            ROWS = len(grid)
            COLS = len(grid[0])
            
            LAND = 2147483647
            q = deque()
            moves = [(0,1), (1,0), (-1, 0), (0,-1)]

            for i in range(ROWS):
                for j in range(COLS):
                    if grid[i][j] == 0:
                        q.append((i, j))

            while q:
                r, c = q.popleft()

                for dr, dc in moves:
                    nr, nc = r+dr, c+dc

                    if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or grid[nr][nc] != LAND:
                        continue

                    grid[nr][nc] = grid[r][c] + 1
                    q.append((nr, nc))
