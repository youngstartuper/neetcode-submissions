class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        for (int i = 0; i < strs[0].size(); i++) {
            char b = strs[0][i];
            for (auto& x: strs) {
                if (x[i] != b) {
                    return strs[0].substr(0, i);
                }
            }
        }
        return strs[0];
    }
};