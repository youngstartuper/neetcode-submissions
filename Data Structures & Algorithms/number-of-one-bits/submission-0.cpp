class Solution {
public:
    int hammingWeight(uint32_t n) {
        int j = 0;
        while (n > 0) {
            j += n & 1;
            n >>= 1;
        }
        return j;
    }
};
