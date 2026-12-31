class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        
        answer : list[int] = [0] * len(prices)
        n = len(prices)

        for i in range(n):
            j = i+1
            while(j < n and prices[j] > prices[i]):
                j += 1
            
            if ( j<n and prices[j] <= prices[i]) :
                answer[i] = prices[i] - prices[j]
            else : 
                answer[i] = prices[i]
        return answer
