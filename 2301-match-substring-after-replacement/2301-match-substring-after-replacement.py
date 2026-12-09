class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = {}
        for pair in mappings:
            old_ch = pair[0]
            new_ch = pair[1]
            if old_ch not in allowed:
                allowed[old_ch] = set()
            allowed[old_ch].add(new_ch)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                a = sub[j]
                b = s[i + j]
                if a == b:
                    continue
                if a in allowed and b in allowed[a]:
                    continue
                matched = False
                break
            if matched:
                return True

        return False