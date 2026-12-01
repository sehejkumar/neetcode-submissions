class Solution:

    def encode(self, strs: List[str]) -> str:
        # encoding: len of str + # + actual string
        res = ""
        for currStr in strs:
            res += str(len(currStr))+ "#"+currStr
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s): #loop through string
            j = i
            while(s[j] != '#'): #keep moving until we hit pound
                j+=1
            strLen = int(s[i:j]) 
            res.append(s[j+1:j+1+strLen])
            i= j+1+strLen
        return res