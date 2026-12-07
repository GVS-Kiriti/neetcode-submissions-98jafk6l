class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict={}
        for k in strs:
            s = "".join(sorted(k))
            if s not in dict:
                dict[s]=[]
            dict[s].append(k)
        return list(dict.values())
            
        