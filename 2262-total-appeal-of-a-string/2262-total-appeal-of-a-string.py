class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        cur = 0
        total = 0
        for i, ch in enumerate(s):
            cur += i - last.get(ch, -1)
            total += cur
            last[ch] = i
        return total