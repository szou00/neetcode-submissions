class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        ## TWO POINTERS I 
        # pointer_one = 0 # points to subarray WITHOUT duplicates
        # pointer_two = 1
        # while pointer_two < len(nums):
        #     if nums[pointer_one] == nums[pointer_two]:
        #         pointer_two += 1
        #     elif pointer_one+1 == pointer_two:
        #         pointer_one += 1
        #         pointer_two += 1
        #     else:
        #         nums[pointer_one+1] = nums[pointer_two]
        #         pointer_one += 1
        # return pointer_one + 1

        ## TWO POINTERS II
        # just compare to the element before it, instead of maintaining a whole new pointer
        # pointer for the subarray without duplicates
        pointer = 1
        for i in range(1,len(nums)):
            if nums[i] != nums[i-1]:
                nums[pointer] = nums[i]
                pointer += 1
        return pointer