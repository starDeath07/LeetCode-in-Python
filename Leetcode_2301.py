class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)

        usable = [[False] * 128 for _ in range(128)]

        for a, b in mappings:
            usable[ord(a)][ord(b)] = True

        for i in range(n - m + 1):
            ok = True

            for j in range(m):
                a = sub[j]
                b = s[i + j]

                if a == b:
                    continue

                if not usable[ord(a)][ord(b)]:
                    ok = False
                    break

            if ok:
                return True

        return False
