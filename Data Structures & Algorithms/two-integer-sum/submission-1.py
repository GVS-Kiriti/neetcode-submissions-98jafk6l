class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict={nums[0]:0}
        for i in range(1,len(nums)):
            k = dict.get(target-nums[i],-1)
            if(k==-1):
                dict.setdefault(nums[i],i)
            else:
                return [k,i]
        return [0,0]
