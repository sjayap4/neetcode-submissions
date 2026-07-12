class Solution:
    def longestPalindrome(self, s: str) -> str:
        #following the two pointer apprpoach for the problem
        #we can store the result in a variable 
        #we will need to use the expanding from the center approach 
        #we need to have two palindrome length sequences on eofr odd and one for even 

        reslen = ""

        for i in range(len(s)):
            #odd length
            l,r = i,i
            while l>=0 and r<len(s) and s[l]==s[r]:
                if (r-l+1)>len(reslen):
                    reslen = s[l:r+1]
                l-=1
                r+=1
            #even length palindrome sequence
            l,r = i,i+1
            while l>=0 and r<len(s) and s[l]==s[r]:
                if (r-l+1)>len(reslen):
                    reslen = s[l:r+1]
                l-=1
                r+=1
            
        return reslen


        
        