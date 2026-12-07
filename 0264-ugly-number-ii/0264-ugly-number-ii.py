class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1] * n
        i2 = i3 = i5 = 0

        for k in range(1, n):
            next2 = ugly[i2] * 2
            next3 = ugly[i3] * 3
            next5 = ugly[i5] * 5
            ugly[k] = min(next2, next3, next5)

            if ugly[k] == next2:
                i2 += 1
            if ugly[k] == next3:
                i3 += 1
            if ugly[k] == next5:
                i5 += 1

        return ugly[n - 1]