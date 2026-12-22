class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        prefix=0
        d={0:-1}

        for i,value in enumerate(nums):
            prefix+=value
            rem=prefix % k

            if rem not in d:
                d[rem]=i
            else:
                if i-d[rem] + 1 > 2:
                    return True
        return False