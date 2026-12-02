class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        fives = tens = 0
        for b in bills:
            if b == 5:
                fives += 1
            elif b == 10:
                fives, tens = fives - 1, tens + 1
            elif b == 20:
                if tens:
                    fives, tens = fives - 1, tens - 1
                else:
                    fives = fives - 3
            
            if fives < 0:
                return False
            
        return fives >= 0 and tens >= 0

