class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        opp = 0
        n = prices.index(max(prices))
        b = prices.index(min(prices))
        if n > b:
            return max(prices) - min(prices)
        for i, e in enumerate(prices):
            if i == len(prices) - 1:
                return opp
            s = max(prices[i + 1:]) - e
            if s > opp:
                opp = s
                print(opp)