class Solution:

    def encode(self, strs: List[str]) -> str:
        new_string = []
        for idx  in range(len(strs)):
            
            for c_idx in range(len(strs[idx])):
                new_string.append(chr(ord(strs[idx][c_idx])+10))
            new_string.append("₹")
        print("".join(new_string))
        return "".join(new_string)
    def decode(self, s: str) -> List[str]:
        final=[]
        new_string=[]
        for idx in range(len(s)):
            if s[idx]=="₹":
                final.append("".join(new_string))
                new_string=[]
            else:  
                new_string.append(chr(ord(s[idx])-10))
        if len(new_string)> 0:
            final.append("".join(new_string))
        print(final)
        return final