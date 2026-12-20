class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            mini = 10**10
            maxi = -(10**18)
            for j in range(i, n):
                maxi = max(maxi, nums[j])
                mini = min(mini, nums[j])
                ans += maxi - mini

        return ans
