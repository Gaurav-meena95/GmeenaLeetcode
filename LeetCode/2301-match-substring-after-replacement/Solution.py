class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        if m > n:
            return False
        d = {}
        for i in mappings:
            old , new = i
            if old in d:
                d[old].add(new)
            else:
                d[old] = {new}
        for i in range(n - m + 1):
            found = True
            for j in range(m):
                c1 = s[i + j]
                c2 = sub[j]
                if c1 != c2 and (c2 not in d or c1 not in d[c2]):
                    found = False
                    break
            if found:
                return True
        return False