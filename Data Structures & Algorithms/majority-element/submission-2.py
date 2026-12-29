class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # moyers boore voting algorithm 

        counter = 1
        element = nums[0]
        for n in nums[1:]:
            if n == element:
                counter += 1
            else:
                counter -= 1
                if counter == 0:
                    element = n
                    counter += 1
        return element

        