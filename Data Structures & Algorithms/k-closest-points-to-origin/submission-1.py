"""
closest = the smallest distance
We want to retain the k smallest
it means we have to kick out the larger ones efficiently
therefore we maintain a max heap, so iits easy to kick the big ones and stay with the k smallest

"""

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for point in points:
            x, y = point
            dist = math.sqrt(x**2 + y**2)
            heapq.heappush(heap, (-dist, point))
        while len(heap) > k:
            heapq.heappop(heap)

        res = []
        while heap:
            res.append(heapq.heappop(heap)[1])
        return res

        

        