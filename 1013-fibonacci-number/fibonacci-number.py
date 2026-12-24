class Solution:
    def fib(self, n: int) -> int:
        if(n == 0 or n == 1):
            return n
        dp: list[int] = [-1] * (n+1)
        dp[0] = 0
        dp[1] = 1

        """ def recursive(n):
            if dp[n] >= 0:
                return dp[n]
            dp[n] = recursive(n - 1) + recursive(n - 2)
            return dp[n] """
        def iterative(n):

            for i in range(2,n+1):
                dp[i] = dp[i-1] + dp[i-2]

            return dp[n]



        return iterative(n)
        #return recursive(n)