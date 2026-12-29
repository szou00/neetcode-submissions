class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        products = [[1, 1] for _ in range(n)]

        # Prefix pass
        product = 1
        for i in range(n):
            products[i][0] = product
            product *= nums[i]

        # Suffix pass
        product = 1
        for i in range(n - 1, -1, -1):
            products[i][1] = product
            product *= nums[i]

        # Build answer
        ans = []
        for i in range(n):
            ans.append(products[i][0] * products[i][1])

        return ans
