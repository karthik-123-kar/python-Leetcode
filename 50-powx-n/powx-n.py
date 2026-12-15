class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        
        result = 1
        power = abs(n)
        while power > 0:
            if power % 2 == 1:
                result *= x
            x *= x
            power = power // 2
        return result if n > 0 else 1/result 
        

        