class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        ans = 0
        index = [-1] * 26

        for i in range(n):
            pos = ord(s[i]) - ord("a")
            ans += (i - index[pos]) * (n - i)
            index[pos] = i

        return ans
