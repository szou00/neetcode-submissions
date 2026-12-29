class Solution:

    ## need to encode in a way that will tell decoder how to split apart strings
    ## use a size followed by a delimiter? to tell length of size
    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            encoded_str += str(len(s)) + "#" + s
        # print(encoded_str)
        return encoded_str

    def decode(self, s: str) -> List[str]:
        index = size_start = 0
        ans = []
        while index < len(s):
            # print(ans, index, size_start)
            while s[index] != "#":
                index += 1
            else: 
                size = int(s[size_start:index])
                ans.append(s[index+1 : index+1+size])
                index = size_start = index+1+size
        return ans
        
