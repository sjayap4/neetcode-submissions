class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        val = dict()
        for i in range(len(nums)):
            subtract = target-nums[i]
            if subtract in val:
                return [val[subtract],i]
            val[nums[i]]=i
        return 0

        