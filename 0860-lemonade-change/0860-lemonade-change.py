class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        five, ten = 0, 0

        for bill in bills:

            if bill==5:
                five+=1

            elif bill==10:
                if five>0:
                    five-=1
                    ten+=1
                else:
                    return False
            
            else:
                if five>=3 or (five>=1 and ten>=1):
                    if ten>=1:
                        ten-=1
                        five-=1
                    else:
                        five-=3
                else:
                    return False
        
        return True