class Solution:

    def encode(self, strs: List[str]) -> str:
        newString = "";
        for i in strs:
            strLength = len(i)
            indexStr = str(strLength) + "#"
            newString = newString + indexStr + i
        
        return newString
            

    def decode(self, s: str) -> List[str]:
        index = 0
        numString = ""
        strList = []
        while index < len(s):
            if s[index] == "#":
                num = int(numString)
                strList.append(s[index + 1 : index + 1 + num])
                index = index + 1 + num
                numString = ""
                continue
            else:
                numString = numString + s[index]

            index += 1
        return strList
