from collections import deque


class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])
        ans = []

        def finder(i: int, j: int) -> list[int]:
            curr = [i, j]

            q = deque()
            q.append((i, j))
            land[i][j] = 0

            while q:
                x, y = q.popleft()

                for r, c in [[1, 0], [0, 1]]:
                    nx = x + r
                    ny = y + c

                    if nx >= m or ny >= n or land[nx][ny] == 0:
                        continue

                    land[nx][ny] = 0
                    curr[0] = max(curr[0], nx)
                    curr[1] = max(curr[1], ny)

                    q.append((nx, ny))

            return curr

        for i in range(m):
            for j in range(n):
                if land[i][j]:
                    curr = finder(i, j)
                    ans.append([i, j, curr[0], curr[1]])

        return ans
