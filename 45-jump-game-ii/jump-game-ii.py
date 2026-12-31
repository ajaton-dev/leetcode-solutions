class Solution:
    def jump(self, nums: list[int]) -> int:

        n = len(nums)

        if(n <= 1) : 
            return 0 

        i = 0
        count = 0
        while i < n - 1:
            j = i
            greedy = -1

            for idx in range(i + 1, min(i + nums[i] + 1, n)):
                if idx == n - 1:
                    return count + 1
                if idx + nums[idx] > greedy:
                    greedy = idx + nums[idx]
                    j = idx

            i = j
            count += 1


        return count 
