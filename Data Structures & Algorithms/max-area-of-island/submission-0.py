class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        rows, cols = len(grid), len(grid[0])
        dirs = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        visit = set()

        def bfs(i, j):
            q = collections.deque()
            visit.add((i, j))
            q.append((i, j))
            area = 1
            print(f'found a piece of new land: {area}')
            while q:
                row, col = q.popleft()
                for dr, dc in dirs:
                    nr, nc = row + dr, col + dc

                    if (nr < 0 or nr >= rows or nc >= cols or nc < 0 or ((nr,nc) in visit) or grid[nr][nc]==0):
                        continue
                    area+=1
                    print(f'piece of new land incremeneted : {area}')
                    visit.add((nr, nc))
                    q.append((nr, nc))

            return area


        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visit and grid[r][c] == 1:
                    area = bfs(r, c)
                    maxArea = max(area, maxArea)

        return maxArea
                    
