class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        a = {}
        for i in nums:
            a[i] = a.get(i, 0) + 1
        return next(i for i, k in a.items() if k == max(a.values()))