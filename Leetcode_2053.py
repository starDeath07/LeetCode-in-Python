from typing import Counter


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        map = Counter(arr)
        count = 0

        for s in arr:
            if map[s] == 1:
                count += 1
                if count == k:
                    return s

        return ""
