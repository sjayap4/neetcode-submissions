class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = nums[0]
        cur_sum = 0
        if len(nums) ==1:
            return nums[0]
        for i in nums:
            if cur_sum<0:
                cur_sum = 0
            cur_sum+=i
            maxSum = max(maxSum,cur_sum)
        return maxSum

        
        