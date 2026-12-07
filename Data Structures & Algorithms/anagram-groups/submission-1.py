class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict={}
        for s in strs:
            count=[0]*26
            for k in s:
                count[ord(k)-ord('a')]+=1
            t = tuple(count)
            if t not in dict:
                dict[t]=[]
            dict[t].append(s)
        return list(dict.values())
            
        