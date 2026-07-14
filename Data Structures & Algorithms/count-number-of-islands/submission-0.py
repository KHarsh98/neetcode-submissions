class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        ROWS = len(grid)
        COLS = len(grid[0])
        visited = [[ False for _ in range(COLS)] for _ in range(ROWS)]

        print(visited)

        def bfs(i,j):

            q = collections.deque()
            visited[i][j] = True
            q.append((i, j))

            while q:
                row, col = q.popleft()
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                
                for dr, dc in directions:
                    nr, nc = row+dr, col+dc

                    if (nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS or grid[nr][nc] == "0" or visited[nr][nc]):
                        continue
                    

                    visited[nr][nc] = True
                    q.append((nr, nc))
    



        for r in range(ROWS):
            for c in range(COLS):
                # piece of land identified -> identify all connected pieces of land
                if grid[r][c] == "1" and not visited[r][c]:
                    print(f'found an island at {r}{c}')
                    bfs(r, c)
                    islands+=1

        print(visited)
        return islands