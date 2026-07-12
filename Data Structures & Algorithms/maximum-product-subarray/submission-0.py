class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        result = nums[0]
        res_min = nums[0]
        res_max = nums[0]

        for i in range(1,len(nums)):
           num = nums[i]
           temp_max = res_max

           res_max = max(num,temp_max*num,res_min*num)
           res_min = min(num,temp_max*num,res_min*num)

           result = max(result,res_max)
        
        return result


        