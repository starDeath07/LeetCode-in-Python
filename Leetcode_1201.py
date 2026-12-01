import math


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        left = min(a, b, c)
        right = 10**21

        AB = math.lcm(a, b)
        BC = math.lcm(b, c)
        AC = math.lcm(a, c)
        ABC = math.lcm(a, BC)

        def ok(mid: int) -> bool:
            count = 0
            count += mid // a
            count += mid // b
            count += mid // c
            count -= mid // AB
            count -= mid // BC
            count -= mid // AC
            count += mid // ABC

            return count >= n

        while left <= right:
            mid = left + (right - left) // 2

            if ok(mid):
                right = mid - 1
            else:
                left = mid + 1

        return left
