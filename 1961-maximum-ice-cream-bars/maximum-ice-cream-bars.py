class Solution:
    def maxIceCream(self, costs: list[int], coins: int) -> int:
        costs.sort()
        n = len(costs)

        total = 0 

        for i in range(n):
            if(costs[i] <= coins):
                total += 1
                coins -= costs[i]
            else:
                break
        return total