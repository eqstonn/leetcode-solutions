class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        left_i = 1

        for right_i in range(1, len(nums)):
            if nums[right_i-1] != nums[right_i]:
                nums[left_i] = nums[right_i]
                left_i += 1
        return left_i