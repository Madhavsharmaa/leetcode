class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max1=0
        curr1=0

        for i in nums:
            if i==1:
                curr1+=1
            else:
                curr1=0
            max1=max(max1,curr1)

        return max1
        