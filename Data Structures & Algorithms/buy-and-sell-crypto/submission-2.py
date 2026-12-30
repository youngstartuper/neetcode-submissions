class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        opp = 0
        for i, e in enumerate(prices):
            if i == len(prices) - 1:
                return opp
            s = max(prices[i + 1:]) - e
            if s > opp:
                opp = s
                print(opp)