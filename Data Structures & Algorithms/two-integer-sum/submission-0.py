class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ## sorting o(logn) complexity
        ## dictionaries o(1) access

        ## let's go with my classic dictionary solution
        my_dict = {}
        for i in range(len(nums)):
            desired_value = target - nums[i]
            if desired_value in my_dict:
                return [my_dict[desired_value], i]
            my_dict[nums[i]] = i
        return []