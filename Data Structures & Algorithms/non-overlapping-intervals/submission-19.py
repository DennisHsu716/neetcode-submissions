class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[0])
        time = 0
        prevent = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prevent:
                prevent = end 
            else:
                prevent = min(prevent, end)
                time += 1
        return time 
