class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        map = {key: value for value, key in enumerate(nums)}

        for first, second in operations:
            i = map[first]
            nums[i] = second
            map[second] = i
        return nums
