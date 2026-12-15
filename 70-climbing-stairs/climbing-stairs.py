#
# @lc app=leetcode id=70 lang=python3
#
# [70] Climbing Stairs
#

# @lc code=start
class Solution:
    def climbStairs(self, n: int) -> int:

        if (n < 1 or n == 1 or n == 2):
            return n
        
        dp : list[int] = [-1] * n # [-1 , -1 , -1 , ... , -1]
        dp[0] = 1
        dp[1] = 2

        # dp  = [1 , 2 , -1 , -1 , ... , -1 ]
        # idx = [0 , 1 ,  2 ,  3 , ... , n-1]
        # step= [1 , 2 ,  3 ,  4 , ... ,  n ]

        def recursion(k) :
            if(dp[k-1] != -1):
                return dp[k - 1]

            dp[k-1] = recursion(k - 1) + recursion(k - 2)
            return dp[k-1]


        return recursion(n)

        
# @lc code=end

