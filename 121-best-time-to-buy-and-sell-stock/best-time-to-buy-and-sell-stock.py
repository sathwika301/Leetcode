class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        min_p=prices[0]
        profit=0
        for p in prices:
            min_p=min(min_p,p)
            profit=max(profit,p-min_p)
        return profit
                
            
sol=Solution()
res=sol.maxProfit(prices = [7,1,5,3,6,4])
print(res)
        