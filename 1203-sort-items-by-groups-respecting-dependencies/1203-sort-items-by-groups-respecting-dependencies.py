from collections import deque, defaultdict

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        g = group[:]
        total = m
        for i in range(n):
            if g[i] == -1:
                g[i] = total
                total += 1

        item_adj = [[] for _ in range(n)]
        item_in = [0] * n
        group_adj = [[] for _ in range(total)]
        group_in = [0] * total

        for i in range(n):
            for j in beforeItems[i]:
                item_adj[j].append(i)
                item_in[i] += 1
                if g[j] != g[i]:
                    group_adj[g[j]].append(g[i])
                    group_in[g[i]] += 1

        def topo(size, adj, indeg):
            q = deque(v for v in range(size) if indeg[v] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == size else []

        group_order = topo(total, group_adj, group_in)
        item_order = topo(n, item_adj, item_in)
        if not group_order or not item_order:
            return []

        buckets = defaultdict(list)
        for it in item_order:
            buckets[g[it]].append(it)

        res = []
        for gr in group_order:
            res.extend(buckets[gr])
        return res