class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        L = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                L[i] = L[i - 1] + 1

        R = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                R[i] = R[i + 1] + 1

        best = max(L)
        for i in range(n):
            if i == 0:
                best = max(best, 1 + R[1])
            elif i == n - 1:
                best = max(best, L[n - 2] + 1)
            else:
                best = max(best, L[i - 1] + 1, R[i + 1] + 1)
                if nums[i - 1] <= nums[i + 1]:
                    best = max(best, L[i - 1] + 1 + R[i + 1])
        return best