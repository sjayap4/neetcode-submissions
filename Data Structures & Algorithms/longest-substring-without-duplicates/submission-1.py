class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        result = 0
        l = 0
        end = len(s)
        for r in range(end):
            while s[r] in char_set:
                char_set.remove(s[l])
                l+=1
            char_set.add(s[r])
            result = max(result,r-l+1)
        return result 


        