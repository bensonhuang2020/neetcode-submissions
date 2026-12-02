class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # essentially, since the customer can only pay with 3 denominations, we can only give them change in 5s or 10s (if they pay with 20, we give 10 + 5 or 5 * 3, if they pay with 10, we give them back 5, if they pay with 5, we just pocket)
        fives = tens = 0
        for b in bills:
            if b == 5:
                fives += 1
            elif b == 10:
                fives, tens = fives - 1, tens + 1
            else:
                if tens:
                    fives, tens = fives - 1, tens - 1
                else:
                    fives = fives - 3
            
            if fives < 0:
                return False
            
        return True

