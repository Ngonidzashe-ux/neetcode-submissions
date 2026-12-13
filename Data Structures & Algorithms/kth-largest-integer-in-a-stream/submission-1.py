
"""
Kth largest stream.

First approach:
You could sort them first. Then take the kth from the end.
Return -1 + 1 -k
This takes O n log n which is very expensive

Second approach
Intialise a min heap with the stream.

Then add the val. Then pop till you have k values left. Return the top value
"""


class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        for num in nums:
            heapq.heappush(self.heap, num)
        self.k = k
        

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
        
