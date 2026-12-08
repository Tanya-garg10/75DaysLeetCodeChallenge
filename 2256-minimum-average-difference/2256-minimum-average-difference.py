class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best, best_idx = float('inf'), 0

        for i, x in enumerate(nums):
            prefix += x
            left = prefix // (i + 1)
            rest = n - i - 1
            right = (total - prefix) // rest if rest else 0
            diff = abs(left - right)
            if diff < best:
                best, best_idx = diff, i

        return best_idx