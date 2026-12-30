class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda r:r[1])

        remove = 0

        last = intervals[0]

        for i in range(1, len(intervals)):
            if intervals[i][0]<last[1]:
                remove+=1

            else:
                last = intervals[i]
        
        return remove