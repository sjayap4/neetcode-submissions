class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        triplets = []

        for count,element in enumerate(nums):
            if element>0:
                break
            if count>0 and element==nums[count-1]:
                continue
            
            i, j = count+1, len(nums)-1

            while i<j:
                sum = nums[count]+nums[i]+nums[j]

                if sum<0:
                    i+=1
                elif sum>0:
                    j-=1
                else:
                    triplets.append([nums[count],nums[i],nums[j]])
                    i+=1
                    while nums[i-1]==nums[i] and i<j:
                        i+=1
        return triplets

        