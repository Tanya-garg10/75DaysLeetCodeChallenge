class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        ok = {(a, b) for a, b in mappings}
        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j in range(m):
                c = s[i + j]
                if sub[j] != c and (sub[j], c) not in ok:
                    break
            else:
                return True
        return False