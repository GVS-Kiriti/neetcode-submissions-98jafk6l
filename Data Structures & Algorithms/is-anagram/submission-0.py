class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)):
            return False
        li1=[0]*26
        li2=[0]*26
        for k in s:
            li1[ord(k)-ord('a')]+=1
        for k in t:
            li2[ord(k)-ord('a')]+=1
        for i in range(26):
            if(li1[i]!=li2[i]):
                return False
        return True

        