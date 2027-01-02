class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix_sum = self.prefix(nums)

        if prefix_sum[len(nums)-1]-prefix_sum[0] == 0:
            return 0
        
        for i in range(1, len(nums)-1):
            if self.side_size(prefix_sum, 0,i-1) == self.side_size(prefix_sum, i+1, len(nums)-1):
                return i
        
        if prefix_sum[len(nums)-2]==0:
            return len(nums)-1
        
        return -1


        

    def prefix(self, nums):
        prefix = [0]*len(nums)
        prefix[0] = nums[0]
        
        for i in range(1, len(nums)):
            prefix[i] = nums[i] + prefix[i-1]

        return prefix    
    
    def side_size(self, nums, l, r):
        if l==0:
            return nums[r]
        
        return nums[r]-nums[l-1]