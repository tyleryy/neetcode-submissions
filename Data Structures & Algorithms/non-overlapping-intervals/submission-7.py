class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort()
        cnt = 0
        prevEnd = intervals[0][1] # safe point? everything before guaranteed not have overlap

        for start, end in intervals[1:]:
            if start >= prevEnd: # not overlapping
                prevEnd = end
            else: # overlapping
                cnt+=1
                prevEnd = min(end, prevEnd) # remove the longer end, keeping smaller end time

        return cnt


        
        # cnt = 0
        # i = 0
        # intervals.sort()

        # while i < len(intervals) - 1:

        #     if intervals[i][1] > intervals[i+1][0]: # first end > next start
        #         cnt += 1
        #         # remove the one with the later end point (more likely to overlap)
        #         if intervals[i][1] > intervals[i+1][1]:
        #             intervals.pop(i)
        #         else:
        #             intervals.pop(i+1)
        #     else:
        #         i += 1
        
        # return cnt