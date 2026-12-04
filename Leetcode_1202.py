from collections import defaultdict
import heapq


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        dsu = DSU(n)

        for u, v in pairs:
            dsu.union(u, v)

        map: defaultdict[int, list[int]] = defaultdict(list[int])

        for i in range(n):
            c = s[i]
            x = dsu.find(i)
            curr = map[x]
            heapq.heappush(curr, c)

        ans = []

        for i in range(n):
            x = dsu.find(i)
            curr = map[x]
            ans.append(heapq.heappop(curr))

        return "".join(ans)


class DSU:
    def __init__(self, n: int) -> None:
        self.parent = [i for i in range(n)]
        self.size = [1] * n

    def find(self, x: int) -> int:
        if self.parent[x] == x:
            return x
        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, u: int, v: int) -> None:
        pu = self.find(u)
        pv = self.find(v)

        if pu != pv:
            if self.size[pu] > self.size[pv]:
                self.parent[pv] = pu
                self.size[pu] += self.size[pv]
            else:
                self.parent[pu] = pv
                self.size[pv] += self.size[pu]
