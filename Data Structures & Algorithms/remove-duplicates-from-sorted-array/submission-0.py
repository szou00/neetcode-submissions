class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        pointer_one = 0 # points to subarray WITHOUT duplicates
        pointer_two = 1
        while pointer_two < len(nums):
            if nums[pointer_one] == nums[pointer_two]:
                pointer_two += 1
            elif pointer_one+1 == pointer_two:
                pointer_one += 1
                pointer_two += 1
            else:
                nums[pointer_one+1] = nums[pointer_two]
                pointer_one += 1
        return pointer_one + 1