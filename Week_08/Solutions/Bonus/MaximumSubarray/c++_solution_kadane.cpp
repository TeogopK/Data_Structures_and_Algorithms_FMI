// https://leetcode.com/problems/maximum-subarray/

class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int localMax = 0;
        int globalMax = INT_MIN;
        for(size_t i = 0; i < nums.size(); i++) {
            localMax = max(nums[i], nums[i] + localMax);
            globalMax = max(globalMax, localMax);
        }

        return globalMax;
    }
};
