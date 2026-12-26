class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        ans=[]
        curr_w1=0
        curr_w2=0
        for i in range(min(len(word1),len(word2))*2):

            if i%2==0:
                ans.append(word1[curr_w1])
                curr_w1+=1
            else:
                ans.append(word2[curr_w2])
                curr_w2+=1

        ans.extend(word1[curr_w1:])
        ans.extend(word2[curr_w2:])

        return "".join(ans)


        