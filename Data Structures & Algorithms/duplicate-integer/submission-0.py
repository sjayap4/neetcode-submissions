class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_list = {}
        for i in range(len(nums)):
            if nums[i] in dict_list:
                return True
            else:
                dict_list[nums[i]] = i
        return False

         