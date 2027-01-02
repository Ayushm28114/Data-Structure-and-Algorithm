class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        
        for i in range(1, len(gain)):
            gain[i] = gain[i-1] + gain[i]
        
        return max(max(gain), 0)