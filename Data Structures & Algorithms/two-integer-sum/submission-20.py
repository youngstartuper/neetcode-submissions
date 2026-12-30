class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, e in enumerate(nums):
            v = target - e
            if v in seen:
                return [seen[v], i]
            else:
                seen[e] = i