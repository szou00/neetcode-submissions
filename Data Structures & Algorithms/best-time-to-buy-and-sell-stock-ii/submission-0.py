class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # buy and sell stock 1:
        # always hold the lowest stock
        # keep track of what's the highest profit 

        # buy and sell stock 2:
        # adding the total profit
        # [7, 1, 5, 3, 6, 4]
        # always hold a stock to potentially sell
        # if new low, replace
        # if new high, sell 
        # i think we're just always looking for relative max/min
        # this is a greedy problem

        profit = 0
        buying_index = 0
        for i in range(1, len(prices)):
            if prices[i] < prices[buying_index]:
                buying_index = i
            else:
                profit += prices[i] - prices[buying_index]
                buying_index = i
        return profit 

