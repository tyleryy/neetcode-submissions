"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

from collections import defaultdict

# sweeping line 
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        events = defaultdict(int) # gather events of when rooms open and close

        for interval in intervals:
            start = interval.start
            end = interval.end
            events[start] += 1
            events[end] -= 1

        minRooms = 0
        curr = 0
        for i, rooms in sorted(events.items()): # sweep over in sorted order and have a running max
            curr += rooms
            minRooms = max(minRooms, curr)

        return minRooms