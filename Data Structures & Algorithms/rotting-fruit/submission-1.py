class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        q = deque()

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 2:
                    q.append((i, j))
        
        count = 0
        size = len(q)
        while q:
            # update size, 1 minute elapsed
            if size == 0:
                count += 1
                size = len(q)

            directions = [[0, 1], [1, 0], [-1, 0], [0, -1]]
            r, c = q.popleft()
            size -= 1

            for d in directions:
                new_r, new_c = r + d[0], c + d[1]
                if new_r < 0 or new_r > row - 1 or new_c < 0 or new_c > col - 1:
                    continue
                if grid[new_r][new_c] == 1:
                    # append new rotten
                    q.append((new_r, new_c))
                    grid[new_r][new_c] = 2

        # final check, one more pass
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1:
                    return -1

        return count