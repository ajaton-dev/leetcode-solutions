class Solution(object):
    '''
        Solving Pick/No-Pick Backtracking problem
        (can be used as the general template)
    '''
    def subsets(self, nums) :

        path = [] # Build each answer here 
        result = [] # Store full solution here 

        def backtrack(i) :

            #* Base case : max depth of path
            if(i == len(nums)):
                result.append(path.copy())
                return 

            #* Pick Branch
            path.append(nums[i])
            backtrack(i+1)
            
            path.pop() #! Backtrack 
            
            #* Not pick Branch
            backtrack(i+1)
        
        backtrack(0) #? Start the method

        return result
# @lc code=end

    #* Time Complexity: O(n * 2^n)
        #? At each index i , we make 2 recursive calls, creating a binary decision tree of height n with 2^n leaf nodes.
        #? At each leaf node, we call path.copy(), which is an O(n) operation in the worst case
        #? Multiplying the 2^n leaf nodes by O(n) copy time gives O(n * 2^n) total time

    #* Total Space Complexity: O(n * 2^n) [Auxiliary Space: O(n)]
        #? Auxiliary space: path list O(n) + call stack O(n) = O(n) 
        #? Input space : nums = O(n)
        #? Output space : result = O(n * 2^n) , since we store 2^n lists with an average length of n/2 (0 <= k <= n), giving O((n/2) * 2^n) = O(n * 2^n)
