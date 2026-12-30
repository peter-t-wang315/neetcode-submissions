class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # count how many bills we get
        bill_count = {5: 0, 10: 0, 20: 0}
        for bill in bills:
            # if we get 20, do we have at least 1 10 and a 5 or at least 3 5s??
            if bill == 20:
                if bill_count[10] > 0 and bill_count[5] > 0:
                    bill_count[10] -= 1
                    bill_count[5] -= 1
                    bill_count[20] += 1
                elif bill_count[5] >= 3: 
                    bill_count[5] -= 3
                    bill_count[20] += 1
                else:
                    return False
            # if we get a 10, do we have at least 1 5?
            elif bill == 10:
                if bill_count[5] < 1:
                    return False
                bill_count[5] -= 1
                bill_count[10] += 1
            else:
                bill_count[5] += 1

        return True