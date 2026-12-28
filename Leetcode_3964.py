class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        ans = 0
        diff = [0] * (n + 1)

        for i in range(n):
            if lights[i]:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])
                diff[left] += 1
                diff[right + 1] -= 1

        for i in range(1, n + 1):
            diff[i] += diff[i - 1]

        i = 0

        while i < n:
            if diff[i] == 0:
                if i + 1 < n:
                    i += 2
                else:
                    i += 1
                ans += 1
            i += 1

        return ans
