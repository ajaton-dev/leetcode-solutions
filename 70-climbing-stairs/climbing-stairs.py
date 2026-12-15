#
# @lc app=leetcode id=70 lang=python3
#
# [70] Climbing Stairs
#

# @lc code=start
class Solution:
    def climbStairs(self, n: int) -> int:

        if (n <= 2):
            return n
        
        dp : list[int] = [-1] * n # [-1 , -1 , -1 , ... , -1]
        dp[0] = 1
        dp[1] = 2

        # dp  = [1 , 2 , -1 , -1 , ... , -1 ]
        # idx = [0 , 1 ,  2 ,  3 , ... , n-1]
        # step= [1 , 2 ,  3 ,  4 , ... ,  n ]

        def iterative():
            for i in range(0 , n) :
                if(dp[i] != -1):
                    continue

                dp[i] = dp[i-1] + dp[i-2]

            return dp[n-1]

        return iterative()

        
# @lc code=end

