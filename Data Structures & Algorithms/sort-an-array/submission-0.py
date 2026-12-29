class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # o(nlogn)
        # basically they want me to implement one of the sorting algorithms
        # insertion sort
        
        # there is always a sorted subarray in the array
        # for every new item outside of subarray
        # sort it in the subarrayu
        # bc it's sorted, it just takes o(1) pass to check where in the array it should be  

        # when the subarray = the main array
        # return the array 

        index = 0
        while index < len(nums)-1:
            j = index+1
            while j > 0 and nums[j-1] > nums[j]:
                temp = nums[j-1]
                nums[j-1] = nums[j]
                nums[j] = temp
                j -= 1
            index += 1
        return nums
            
