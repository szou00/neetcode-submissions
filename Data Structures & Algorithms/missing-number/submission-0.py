## easy solution: use an array of True/False with [False] * len(nums) - O(n) space and O(n) runtime

class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        num_exists = [False] * (len(nums)+1)
        for n in nums:
            num_exists[n] = True
        for i in range(len(num_exists)):
            if num_exists[i] == False:
                return i
        return -1