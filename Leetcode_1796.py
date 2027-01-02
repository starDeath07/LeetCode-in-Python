class Solution:
    def secondHighest(self, s: str) -> int:
        ans = -1
        temp = -1

        for c in s:
            if c.isdigit():
                val = int(c)
                if val > temp:
                    ans = temp
                    temp = val

                elif val != temp and val > ans:
                    ans = val

        return ans
