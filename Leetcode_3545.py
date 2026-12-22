class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = 0
        freq = [0] * 26

        for c in s:
            index = ord(c) - ord("a")
            freq[index] += 1
            if freq[index] == 1:
                count += 1

        if count <= k:
            return 0

        freq.sort()
        ans = 0

        for val in freq:
            if count == k:
                break
            if val != 0:
                ans += val
                count -= 1

        return ans
