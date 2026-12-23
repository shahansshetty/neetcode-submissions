class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum=float('-inf')
        max_sum=float('-inf')

        for n in nums:
            if current_sum+n > n:
                current_sum=current_sum+n
            else:
                current_sum=n
            
            if current_sum>max_sum:
                max_sum=current_sum
            
        return max_sum