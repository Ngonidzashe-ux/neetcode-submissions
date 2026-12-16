
"""
Let pq = priority queue which is a min heap
Let cycles = 0
Let currentPriority = 0
Let counter = Counter(tasks)
for each task in counter:
    add to pq with a priority of 0

While pq:
    task, priority = pq[0]
    if priority <= currentPriority:
        pop from the heap
        counter[task]-=1:
        if counter[task] != 0:
            push to heap (task, priority + n + 1)
    
    cycles += 1
    curretnPriority+=1
    



"""
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = []
        cycles = 0
        currentPriority = 0
        counts = Counter(tasks)

        for task in counts:
            heapq.heappush(heap, (0, task))
        
        while heap:
            priority, task = heap[0]
            if priority <= currentPriority:
                heapq.heappop(heap)
                counts[task] -= 1
                if counts[task] != 0:
                    heapq.heappush(heap, (priority + n + 1, task))
            cycles += 1
            currentPriority +=1
        return cycles
        # [(X, 3), (Y, 3)]
        