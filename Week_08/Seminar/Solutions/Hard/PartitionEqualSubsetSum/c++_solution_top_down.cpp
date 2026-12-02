// https://leetcode.com/problems/partition-equal-subset-sum/

class Solution {
    // 0 -> empty
    // 1 -> false
    // 2 -> true
    int dp[201][20001] = { 0 };
    bool eqSum(vector<int>& nums, size_t index, int sum) {
        if(sum <= 0 || index == -1) {
            return sum == 0;
        }

        if(dp[index][sum] != 0) {
            return dp[index][sum] == 2;
        }

        dp[index][sum] = (
            eqSum(nums, index - 1, sum - nums[index]) ||
            eqSum(nums, index - 1, sum)
        ) ? 2 : 1;
        return dp[index][sum] == 2;
    }

public:
    bool canPartition(vector<int>& nums) {
        int totalSum = 0;
        for (int num : nums) {
            totalSum += num;
        }
        if (totalSum % 2 != 0) return false;
        int subSetSum = totalSum / 2;

        return eqSum(nums, nums.size() - 1, subSetSum);
    }
    // nums.sum = n
    // is there a subset with sum n / 2?
};
