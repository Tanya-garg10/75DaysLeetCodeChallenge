from itertools import combinations

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        LIM = 10**5
        order = sorted(range(n), key=lambda i: nums[i])
        cand = list(dict.fromkeys(order[:3] + order[-3:]))

        replace_options = list(cand)
        if n > len(cand):
            replace_options.append(None)  

        best = None
        for r in replace_options:
            pool = [nums[i] for i in cand if i != r]
            if len(pool) < 2:
                continue
            prods = [a * b for a, b in combinations(pool, 2)]
            hi, lo = max(prods), min(prods)
            val = max(hi * LIM, lo * -LIM)
            if best is None or val > best:
                best = val
        return best