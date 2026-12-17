class Solution:
    def findMaxLength(self, nums: List[int]) -> int:

        res,d,zero,one=float('-inf'),{},0,0
        for i,value in enumerate(nums):
            if value==0:
                zero+=1
            else:
                one+=1
            
            diff=zero-one

            if diff==0:
                res=max(res,i+1)

            if diff not in d:
                d[diff]=i
            else:
                res=max(res,i-d[diff])

        return 0 if res==float('-inf') else res
        
