class Solution:
    def countSubstrings(self, s: str) -> int:
        #find all the unique palindromic substrings
        count=0

        for i in range(len(s)):
            #odd length
            l,r = i,i
            while l>=0 and r<len(s) and s[l]==s[r]:
                pal_s = s[l:r+1]
                count+=1
                l-=1
                r+=1
            l,r = i,i+1
            while l>=0 and r<len(s) and s[l]==s[r]:
                pal_s = s[l:r+1]
                count+=1
                l-=1
                r+=1
        
        return count

        