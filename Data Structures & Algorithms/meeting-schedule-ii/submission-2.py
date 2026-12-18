"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

from collections import defaultdict

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        events = defaultdict(int)

        for interval in intervals:
            start = interval.start
            end = interval.end
            events[start] += 1
            events[end] -= 1

        minRooms = 0
        curr = 0
        for i, rooms in sorted(events.items()):
            curr += rooms
            minRooms = max(minRooms, curr)

        return minRooms