class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # another solution - build a dictionary 
        # key: value 
        # value: list containing all the indices that the value exists at - tbh 
        # at the end, go through the dict and check if any of the lists are greater than 1

        # EVEN BETTER SOLUTION: just use a set duh
        my_set = set()
        for i in range(len(nums)):
            current_number = nums[i]
            if current_number in my_set:
                return True
            else:
                my_set.add(current_number)
        return False