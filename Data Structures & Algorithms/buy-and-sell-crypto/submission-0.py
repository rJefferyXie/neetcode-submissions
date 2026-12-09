class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # general approach is to keep track of the lowest offer you can buy at, and keep track 
        # of the maximum profit you can obtain so far.

        # we loop through the array
        # [10, 1, 5, 6, 7, 1]
        # min --> 10, prof --> 0
        # min --> 1, prof --> 0
        # min --> 1, prof --> 4
        # min --> 1, prof --> 5
        # min --> 1, prof --> 6
        # min --> 1, prof --> 6

        # O(n) time complexity, O(1) space complexity where n is len of prices

        minValue = float('inf')
        maxProfit = 0

        for price in prices:
            minValue = min(minValue, price)
            maxProfit = max(maxProfit, price - minValue)
        
        return maxProfit