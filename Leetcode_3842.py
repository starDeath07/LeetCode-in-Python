class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = [0] * 101

        for i in bulbs:
            freq[i] += 1

        ans: list[int] = []

        for i in range(101):
            if freq[i] and freq[i] % 2 != 0:
                ans.append(i)

        return ans
