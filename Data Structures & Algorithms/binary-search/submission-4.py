class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = -1
        if nums and target == nums[0]:
            return 0
        while left < len(nums) // 2 + 1:
            if nums[left] == target:
                return left
            if nums[right] == target:
                return len(nums) + right
            left += 1
            right -= 1
        return -1