class Solution:
    def integerBreak(self, n: int) -> int:
        # remainder n by 3
        remainder = n % 3
        divideAmount = n // 3

        if n == 2:
            return 1
        if n == 3:
            return 2
        # if remainder is 1: subtract 1 from remainder and math
        if remainder == 1:
            remainder = 4
            divideAmount -= 1
        # if remainder is 0: math
        if remainder == 0:
            remainder = 1

        print(remainder, divideAmount, 3**divideAmount)
        return remainder * (3 ** divideAmount)