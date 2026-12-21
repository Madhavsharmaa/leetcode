class Solution:
    def maximumTime(self, time: str) -> str:
        time_ar=list(time)
        h=time.split(':')[0]
        m=time.split(":")[1]



        if h[0]=='?':
            if h[1] == "?" or h[1] <= "3":
                time_ar[0]='2'
            else:
                time_ar[0]='1'

        if h[1]=='?':
            if h[0] in ['1', '0']:
                time_ar[1]='9'
            else:
                time_ar[1]='3'


        if m[0]=='?':
            time_ar[3]='5'

        if m[1]=='?':
            time_ar[4]='9' 

        return "".join(time_ar)


        