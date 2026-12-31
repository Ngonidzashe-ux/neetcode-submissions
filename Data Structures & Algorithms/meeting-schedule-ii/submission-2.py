"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        start = [i.start for i in intervals]
        end = [i.end for i in intervals]
        start.sort()
        end.sort()
        s, e = 0, 0
        res = 0
        cur = 0
        while s < len(start):
            if start[s] < end[e]:
                cur+=1
                s+=1
            elif start[s] > end[e]:
                cur-=1
                e+=1
            else:
                s+=1
                e+=1
            res = max(res, cur)
        return res

        