class Solution:
    def evalRPN(self, tokens: list[str]) -> int:

        st=[]
        for c in tokens:
            ans=0
            if c not in "+-/*":
                st.append(int(c))
            else:
                if  c=='+':
                    ans=st[-1]+st[-2]
                    st.pop()
                    st.pop()
                    st.append(ans)
                elif  c=='*':
                    ans=st[-1]*st[-2]
                    st.pop()
                    st.pop()
                    st.append(ans)
                elif  c=='/':
                    ans=int(st[-2]/st[-1])
                    st.pop()
                    st.pop()
                    st.append(ans)
                else:
                    ans=st[-2]-st[-1]
                    st.pop()
                    st.pop()
                    st.append(ans)
        return st[0]



                