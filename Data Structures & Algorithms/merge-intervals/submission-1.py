class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        i = 0
        intervals.sort()
        # sort start time asc
        while i < len(intervals) - 1:
            # print(intervals[i])
            if intervals[i][1] >= intervals[i+1][0]: # merge cond.
                newInterval = [min(intervals[i][0], intervals[i+1][0]), max(intervals[i][1], intervals[i+1][1])]
                intervals.pop(i)
                intervals.pop(i)
                intervals.insert(i, newInterval)
            else:
                i += 1
        return intervals
            