class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        i, j, k = 0, 0, 0

        while i < n and j < m:
            if s[i] == t[j]:
                i += 1
            i = max(i, k + 1)
            if s[k] == t[j]:
                k += 1
            j += 1

        return i == n
