class Solution:
    def hammingWeight(self, n: int) -> int:
        x=format(n, 'b')
        x=list(str(x))
        c=0
        for i in x:
            if i=='1':
                c+=1
        return c
        