from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph: defaultdict[int, list[int]] = defaultdict(list[int])
        group_graph: defaultdict[int, list[int]] = defaultdict(list[int])
        item_indegree: list[int] = [0] * n
        group_indegree: list[int] = [0] * m

        for i in range(n):
            for before in beforeItems[i]:
                if group[i] == group[before]:
                    item_graph[before].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[before]].append(group[i])
                    group_indegree[group[i]] += 1

        sorted_items = self.topo_Sort(item_graph, item_indegree)
        if len(sorted_items) != n:
            return []

        sorted_group = self.topo_Sort(group_graph, group_indegree)

        if len(sorted_group) != m:
            return []

        ans = [0] * n
        index = 0

        group_items = defaultdict(list[int])

        for item in sorted_items:
            group_items[group[item]].append(item)

        for g in sorted_group:
            for item in group_items[g]:
                ans[index] = item
                index += 1

        return ans

    def topo_Sort(
        self, graph: defaultdict[int, list[int]], indegree: list[int]
    ) -> list[int]:
        list: list[int] = []
        queue: deque[int] = deque()

        for i, degree in enumerate(indegree):
            if degree == 0:
                queue.append(i)

        while queue:
            curr = queue.popleft()
            list.append(curr)

            for next in graph[curr]:
                indegree[next] -= 1
                if indegree[next] == 0:
                    queue.append(next)

        return list
