class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_sum = {}

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in dict_sum:
                return [dict_sum[diff],i]
            dict_sum[nums[i]] = i
        