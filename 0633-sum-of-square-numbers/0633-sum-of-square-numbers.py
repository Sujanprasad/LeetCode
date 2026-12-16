class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a=0
        b=int(c**0.5)

        while a<=b:
            t=a*a+b*b
            if  t==c:
                return True
            elif t < c:
                a+=1
            else:
                b-=1
        
        return False