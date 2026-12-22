class Solution:
    def isValid(self, s: str) -> bool:
        paths={'}':'{', ']':'[', ')':'('}
        st=[]
        for c in s:
            if c in '{[(':
                st.append(c)
            elif st and st[-1]==paths[c]:
                st.pop()
            else:
                return False
        return  not st


        