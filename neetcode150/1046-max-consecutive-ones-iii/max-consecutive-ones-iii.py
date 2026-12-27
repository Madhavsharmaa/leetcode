class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:

        maxi,r,l=0,0,0
        z=0
        n=len(nums)

        while r<n:
            if nums[r]==0:
                z+=1
            
            if z>k:
                if nums[l]==0:
                    z-=1
                l+=1
            
            r+=1
            maxi=max(maxi, r-l)

        return maxi



