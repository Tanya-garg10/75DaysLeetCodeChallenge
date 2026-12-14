class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            below = [0] * n
            total = 0
            for i in range(m - 1, -1, -1):
                cur = [0] * n
                for j in range(n):
                    if g[i][j] == 0:
                        continue
                    if i == m - 1 or j == 0 or j == n - 1:
                        cur[j] = 1
                    else:
                        cur[j] = 1 + min(below[j - 1], below[j], below[j + 1])
                    total += cur[j] - 1
                below = cur
            return total

        return count(grid) + count(grid[::-1])