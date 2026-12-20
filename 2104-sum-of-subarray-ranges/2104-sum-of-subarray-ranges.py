class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_extremes(is_max):
            total = 0
            stack = [] 
            for i in range(n + 1):
                cur = nums[i] if i < n else (float('inf') if is_max else float('-inf'))
                while stack and ((nums[stack[-1]] < cur) if is_max else (nums[stack[-1]] > cur)):
                    mid = stack.pop()
                    left = mid - (stack[-1] if stack else -1)
                    right = i - mid
                    total += nums[mid] * left * right
                stack.append(i)
            return total

        return sum_extremes(True) - sum_extremes(False)