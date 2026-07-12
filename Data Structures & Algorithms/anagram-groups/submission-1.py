class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dict_vals = defaultdict(list)

        for i in strs:
            val = i
            sorted_list = sorted(i)
            dict_vals[''.join(sorted_list)].append(val)

        return list(dict_vals.values())

        

        