class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        max_product,cur_min,cur_max=nums[0] , nums[0] , nums[0]

        for i in range(1,len(nums)):
            old_max= cur_max

            cur_max=max(nums[i],old_max*nums[i],cur_min*nums[i])
            cur_min=min(nums[i],old_max*nums[i],cur_min*nums[i])
            max_product=max(cur_max,max_product)

        return max_product