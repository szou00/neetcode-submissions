class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # with a single pass, keep incrementing how many subarrays alr exist with the sum
        # calculate how often current_sum - k exists in the map

        current_sum = 0
        ans = 0
        sum_map = defaultdict(int)
        sum_map[0] = 1
        for n in nums:
            current_sum += n
            if sum_map[current_sum - k] != 0:
                ans += sum_map[current_sum - k]
            sum_map[current_sum] += 1
        return ans

        ## current_sum = 4
        ## {0:1, 2:2, -1:1, 4:1}
        ## ans = 4

