
"""
kth largest = we want to keep the k largest elements
We want to get rid of the small elements
We can do that efficienty by having a min heap


"""

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        while len(nums) > k:
            heapq.heappop(nums)
        return nums[0]