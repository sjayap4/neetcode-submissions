class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dict_vals = defaultdict(list)
        final_list = []

        for i in strs:
            val = i
            sorted_list = sorted(i)
            dict_vals[''.join(sorted_list)].append(val)

        for i in dict_vals:
            final_list.append(dict_vals[i])

        return final_list  

        

        