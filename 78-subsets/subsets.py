#
# @lc app=leetcode id=78 lang=python
#
# [78] Subsets
#

# @lc code=start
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
    
print(Solution.subsets(None,[1 , 2 , 3])) 

# @lc code=end

