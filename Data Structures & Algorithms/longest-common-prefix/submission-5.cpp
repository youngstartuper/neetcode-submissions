#include <string>

class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        int a = 0;
        std::string b = "";
        for (char x: strs[0]) {
            b += x;
            a++;
            for (const auto& h: strs) {
                if (h.substr(0, a) != b) {
                    b.pop_back();
                    return b;
                }
            }
        }
        return b;
    }
};