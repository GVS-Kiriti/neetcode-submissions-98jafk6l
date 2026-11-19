class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        unordered_map<int,int>umap;
        umap[0]=1;
        int ret = 0;
        int len = nums.size();
        int sum = 0;
        for(int i=0;i<len;i++){
            sum+=nums[i];
            if(umap.find(sum-k)!=umap.end()){
                ret+=umap[sum-k];
            }
            umap[sum]+=1;
        }   
        return ret;
    }
};