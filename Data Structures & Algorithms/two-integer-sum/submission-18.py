class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in nums:
            n = target - i
            m = nums.index(i)
            s = nums
            s[m] = 67.67
            if n in s:
                return [m, s.index(n)]