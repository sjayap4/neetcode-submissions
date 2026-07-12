class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        dict_count = {}
        freq_list = [[] for i in range(len(nums)+1)]

        for i in nums:
            dict_count[i] = dict_count.get(i,0) + 1
        for n,c in dict_count.items():
            freq_list[c].append(n)
        
        res = []
        for val in range(len(freq_list)-1,0,-1):
            for n in freq_list[val]:
                res.append(n)
                if len(res)==k:
                    return res
        
       


