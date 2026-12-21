class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        time = 0
        intervals.sort(key=lambda x:x[0])
        prevent = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prevent:
                prevent = end 
            else:
                prevent = min(end, prevent)
                time += 1
        return time 