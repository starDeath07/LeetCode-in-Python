from functools import cache


class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        pre = [0] * n

        for u, v in edges:
            pre[v] |= 1 << u

        @cache()
        def dfs(mask: int):
            if mask == (1 << n) - 1:
                return 0

            pos = mask.bit_count() + 1
            ans = float("-inf")

            for i in range(n):
                bit = 1 << i
                if mask & bit:
                    continue

                if (pre[i] & mask) != pre[i]:
                    continue

                ans = max(ans, score[i] * pos + dfs(mask | bit))

            return ans

        return dfs(0)
