class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda row:row[0])
        
        i = 0
        a=intervals[0]
        merged = []

        for i in range(1,len(intervals)):
            if intervals[i][0] <= a[1]:
                a[1] = max(intervals[i][1], a[1])
            
            else:
                merged.append(a)
                a = intervals[i]
        merged.append(a)
        return merged