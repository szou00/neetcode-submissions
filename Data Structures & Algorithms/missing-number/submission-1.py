## easy solution: use an array of True/False with [False] * len(nums) - O(n) space and O(n) runtime

# class Solution:
#     def missingNumber(self, nums: List[int]) -> int:
#         num_exists = [False] * (len(nums)+1)
#         for n in nums:
#             num_exists[n] = True
#         for i in range(len(num_exists)):
#             if num_exists[i] == False:
#                 return i
#         return -1

# FOLLOW-UP: use math!!
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        expected_sum = 0 
        for n in range(len(nums)+1):
            expected_sum += n
        
        actual_sum = 0
        for n in nums:
            actual_sum += n

        return expected_sum - actual_sum
        