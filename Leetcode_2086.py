class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        ans = 0
        start = 0

        while start < n:
            if hamsters[start] == "H":
                if start + 1 < n and hamsters[start + 1] == ".":
                    ans += 1
                    start += 2
                elif start > 0 and hamsters[start - 1] == ".":
                    ans += 1
                else:
                    return -1
            start += 1

        return ans
