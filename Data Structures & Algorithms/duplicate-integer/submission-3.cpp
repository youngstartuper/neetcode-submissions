class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> x;
        for (int b: nums) {
            if (x.contains(b)) {
                return true;
            }
            x.insert(b);
        }
        return false;
    }
};