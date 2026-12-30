class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return True if list(dict.fromkeys(nums)) != nums else False 