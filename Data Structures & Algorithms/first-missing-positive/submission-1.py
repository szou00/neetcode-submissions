class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        ### DIRECT ADDRESSING CAN WORKK
        ## first positive integer has to be between 1...len(n)+1

        values = [0] * len(nums)
        for n in nums:
            if n > 0 and n < len(values)+1:
                values[n-1] = 1
        for i in range(len(values)):
            if values[i] == 0:
                return i+1
        return len(values)+1
