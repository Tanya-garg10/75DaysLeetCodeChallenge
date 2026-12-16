class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)

        def check(i: int, j: int) -> bool:
            if i > 1 and num[0] == '0':
                return False
            if j - i > 1 and num[i] == '0':
                return False

            a = int(num[:i])
            b = int(num[i:j])
            k = j

            while k < n:
                c = a + b
                s = str(c)
                if not num.startswith(s, k):
                    return False
                k += len(s)
                a, b = b, c

            return True

        for i in range(1, n // 2 + 1):
            for j in range(i + 1, n):
                if max(i, j - i) > n - j:
                    continue
                if check(i, j):
                    return True
        return False