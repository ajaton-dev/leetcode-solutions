class Solution:
    def maxIceCream(self, costs: list[int], coins: int) -> int:
        costs.sort()
        n = len(costs)

        total = 0 

        for cost in costs:
            if(cost <= coins):
                total += 1
                coins -= cost
            else:
                break
        return total