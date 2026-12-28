class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        # small, size = float('-inf'), 0

        i, j = 0, 0
        count = float('inf')
        sum = 0

        while j<len(nums):
            sum += nums[j]
            if sum >= target:
                count = min(count, (j-i)+1)
                
                while sum>=target:
                    sum-=nums[i]
                    i+=1

                    if sum >= target:
                        count = min(count, (j-i)+1)
            
            j+=1
        
        if count == float('inf'):
            return 0
        
        return count