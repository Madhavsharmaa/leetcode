class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        five=ten=twnty=0
        remChange=0

        for v in bills:

            if v==10 and five>=1:
                ten+=1
                five-=1

            
            elif v==20:
                if ten>=1 and five>=1:
                    ten-=1
                    five-=1
                elif five>=3:
                    five-=3
                else:
                    return False

            elif v==5:
                five+=1
            
            else:
                return False 
        return True
        