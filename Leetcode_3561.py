class Solution:
    def resultingString(self, s: str) -> str:
        n = len(s)
        ans: list[str] = []

        for i in range(n):
            if ans and abs(ord(ans[-1]) - ord(s[i])) in [1, 25]:
                ans.pop()
            else:
                ans.append(s[i])

        return "".join(ans)
