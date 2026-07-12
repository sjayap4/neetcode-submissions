class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        count = 0
        char_set = set()
        for r in range(len(s)):
            while s[r] in char_set:
                char_set.remove(s[l])
                l+=1
            char_set.add(s[r])
            cur_count = r-l+1
            count = max(count,cur_count)
        return count


        