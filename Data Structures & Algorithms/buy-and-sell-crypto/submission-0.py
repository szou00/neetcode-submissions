class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # two pointers 
        # left pointer = buy price
        # right pointer = sell price
        # if r < l, u have a new better buying price so set the left pointer
        profit = 0
        buy_index = 0
        for i in range(1,len(prices)):
            if prices[i] < prices[buy_index]:
                buy_index = i
            if prices[i] - prices[buy_index] > profit:
                profit = prices[i] - prices[buy_index]
        return profit