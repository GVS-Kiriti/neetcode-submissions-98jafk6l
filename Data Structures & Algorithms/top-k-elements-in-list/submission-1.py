class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict={}
        ret=[]
        for num in nums:
            if num not in dict:
                dict[num]=0
            dict[num]+=1
        ranked_li = sorted(dict,key=dict.get,reverse=True)
        return ranked_li[:k]