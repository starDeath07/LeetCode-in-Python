class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        min_diff = 10**18
        index = 0
        curr = 0

        for i in range(n):
            curr += nums[i]
            left = curr // (i + 1)
            right = 0 if i == n - 1 else (total - curr) // (n - 1 - i)
            diff = abs(left - right)

            if diff < min_diff:
                min_diff = diff
                index = i

        return index
