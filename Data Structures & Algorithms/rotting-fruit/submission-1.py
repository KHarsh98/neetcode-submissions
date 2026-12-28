class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        dirs = [(0,1), (1,0), (-1, 0), (0, -1)]

        q = deque()

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2:
                    q.append((i, j))
        
        time = 0
        while q:
            # process each level before increasing time
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if nr >= ROWS or nr < 0 or nc >= COLS or nc < 0 or grid[nr][nc] != 1:
                        continue

                    grid[nr][nc] = 2 # make it rot
                    q.append((nr, nc)) # add new corrupted fruit to the queue
            # time increment after each wave but only if there are any more oranges therefore next wave
            if q:
                time += 1

        # check if there are any fresh fruits left
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    return -1

        return time
            





