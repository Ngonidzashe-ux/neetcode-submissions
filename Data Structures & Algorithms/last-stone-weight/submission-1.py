class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-x for x in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            x, y = -heapq.heappop(stones), -heapq.heappop(stones)
            if x > y:
                heapq.heappush(stones, y - x)
            elif x < y:
                heapq.heappush(stones, x - y)
            else:
                pass
        if stones:
            return -stones[0]
        return 0

        