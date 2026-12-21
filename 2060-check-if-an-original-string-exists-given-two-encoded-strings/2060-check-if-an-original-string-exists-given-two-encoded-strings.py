from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dp(i, j, diff):
            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                v = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    v = v * 10 + int(s1[k])
                    if dp(k + 1, j, diff + v):
                        return True

            if j < m and s2[j].isdigit():
                v = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    v = v * 10 + int(s2[k])
                    if dp(i, k + 1, diff - v):
                        return True

            if diff == 0:
                if i < n and j < m and s1[i].isalpha() and s2[j].isalpha() and s1[i] == s2[j]:
                    return dp(i + 1, j + 1, 0)
            elif diff > 0:
                if j < m and s2[j].isalpha():
                    return dp(i, j + 1, diff - 1)
            else:
                if i < n and s1[i].isalpha():
                    return dp(i + 1, j, diff + 1)
            return False

        return dp(0, 0, 0)
        