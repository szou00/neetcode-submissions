class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        ### DIRECT ADDRESSING CAN WORKK
        ## first positive integer has to be between 1...len(n)+1

        values = [0] * (len(nums)+1)
        for n in nums:
            if n > 0 and n < len(values):
                values[n] = 1
        for i in range(1,len(values)):
            if values[i] == 0:
                return i
        return len(values)
