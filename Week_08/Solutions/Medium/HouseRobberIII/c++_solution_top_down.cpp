// https://leetcode.com/problems/house-robber-iii/

class Solution {
    unordered_map<TreeNode*, int> m;
    int dfs(TreeNode* curr) {
        if(!curr) {
            return 0;
        }

        auto iter = m.find(curr);
        if(iter != m.end()) {
            return (*iter).second;
        }

        int withCurr = curr->val;
        if(curr->left) {
            withCurr += dfs(curr->left->left) + dfs(curr->left->right);
        }
        if(curr->right) {
            withCurr += dfs(curr->right->left) + dfs(curr->right->right);
        }

        int withoutCurr = dfs(curr->left) + dfs(curr->right);
        return m[curr] = max(withCurr, withoutCurr);
    }
public:
    int rob(TreeNode* root) {
        return dfs(root);
    }
};
