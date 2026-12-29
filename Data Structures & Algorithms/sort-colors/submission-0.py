class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = [0]*3
        for n in nums:
            count[n] += 1
        ## modify the array, we'll just write over it
        index = 0
        for value in range(len(count)):
            occurences = count[value]
            while occurences > 0:
                nums[index] = value
                occurences -= 1
                index += 1
