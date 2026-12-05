class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        l=0
        ans=[]
        dq=collections.deque()

        for h in range(len(nums)):
            while dq and nums[dq[-1]]<nums[h]:
                dq.pop()
            dq.append(h)

            if l>dq[0]:
                dq.popleft()

            if h>=k-1:
                ans.append(nums[dq[0]])
                l+=1
            
        return ans

        