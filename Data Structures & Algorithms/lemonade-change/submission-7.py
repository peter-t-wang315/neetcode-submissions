class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # count how many bills we get
        fives, tens = 0, 0
        for bill in bills:
            if bill == 5:
                fives += 1
            elif bill == 10:
                fives -= 1
                tens += 1
            elif tens > 0:
                tens -= 1
                fives -= 1
            else:
                fives -= 3
            if fives < 0:
                return False

        return True