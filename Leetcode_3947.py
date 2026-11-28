class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        n = len(items)
        freq: list[int] = [0] * (n + 1)
        fact: list[int] = [0] * (n + 1)
        mini = 10**10
        ans = 0

        for i in range(n):
            freq[items[i][0]] += 1
            mini = min(mini, items[i][1])

        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                fact[i] += freq[j]

        items.sort(key=lambda x: x[1])
        limit = 2 * mini

        for factor, price in items:
            if price > limit:
                break

            count = fact[factor] - 1
            can_buy = min(count, budget // price)
            ans += can_buy * 2
            budget -= can_buy * price

        return ans + budget // mini
