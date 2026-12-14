class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def finder(matrix: list[list[int]]) -> int:
            count = 0

            for i in range(1, m):
                for j in range(1, n - 1):
                    if matrix[i][j] and matrix[i - 1][j]:
                        height = min(matrix[i - 1][j - 1], matrix[i - 1][j + 1])
                        count += height
                        matrix[i][j] = height + 1

            return count

        updown = [row[:] for row in grid[::-1]]

        ans = finder(grid)
        ans += finder(updown)

        return ans
