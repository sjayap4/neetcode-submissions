class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in strs:
            encoded_string+=str(len(i))+'#'+i
        
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        string = 0
        while string < len(s):
            j = string
            while s[j]!='#':
                j = j+1
            length = int(s[string:j])
            decoded_string.append(s[j+1:j+1+length])
            string = j+1+length
        return decoded_string