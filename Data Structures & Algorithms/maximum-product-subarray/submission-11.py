class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_max = 0
        curr_min = 0
        res = 0

        for i in range(len(nums)):
            old_max = curr_max
            old_min = curr_min

            curr_max = max(nums[i], old_max * nums[i], old_min * nums[i])
            curr_min = min(nums[i], old_max * nums[i], old_min * nums[i])
        
            res = max(res, curr_max)
        return res 