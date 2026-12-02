from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = [''] * n
        for idxs in groups.values():
            chars = sorted(s[i] for i in idxs)
            for i, c in zip(idxs, chars):
                res[i] = c  

        return ''.join(res)