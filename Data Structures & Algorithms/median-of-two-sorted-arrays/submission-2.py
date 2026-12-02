"""
Understand:
Correct
Your approach. Find the median of A and of B. If A's median ≤ B's median, discard the lower part of A and the upper part of B. This fails when the arrays have different lengths, because the removed amounts differ. Removing unequal amounts from the low and high sides shifts the position of the median. Example: [1,2,3] and [4..13] has median 7, but after discarding 1 element from the low end and 5 from the high end, the median becomes 5.

Fix 1: kth smallest. Find the kth smallest efficiently by discarding k/2 elements from both arrays each round. Use k = (n+m)//2 (plus its neighbor for an even total).

Fix 2: binary search on the partition.

Let half = (n + m + 1) // 2 and make A the shorter array.
Binary search i, the number of elements A puts in the left half.
Then j = half - i is the number from B.
Let l1, r1, l2, r2 be the elements just left and right of each cut (±inf at the edges).
The partition is valid when l1 <= r2 and l2 <= r1.
If l1 > r2, move i left. If l2 > r1, move i right.
Return max(l1, l2) for an odd total, or the average of max(l1, l2) and min(r1, r2) for an even total.   







Wrong()
Return the median value among all the elements of the two arrays

Plan:
if both arrays are empty:
    return 0

LeftMedian = 1.5
RightMedian = 3
Median cant be < 1.5 and cant be > 3
So eliminate the half < 1.5 and eliminate > 3


left = 2, right = 3

1,1,2,3,7,8

1,3, 7.   1,2,8
2 <= 3
1,3 2,8

1,2,3,8

2<=

2,3

2,6.  1, 2 4, 67
if both arrays are empty:
    return 0

Calculate the left and right medians of the current arrays
Eliminate the half of left thats not in the range
Eliminate the half of right thats not in the range
Do this until we are left with at most one element from each side
Then either take one of them or the average and make them the answer
"""


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if not nums1 and not nums2:
            return -1
        if len(nums1) <= len(nums2):
            a, b = nums1, nums2
        else:
            a, b = nums2, nums1
        total = len(a) + len(b)
        half = total // 2

        l, r = 0, len(a) - 1
        while True:
            mid = (l + r) // 2
            aLeft = a[mid] if mid >= 0 else float("-infinity")
            aRight =  a[mid + 1] if mid + 1 < len(a) else float("infinity")
            bLeft = b[half - mid - 2] if half - mid - 2 >= 0 else float("-infinity")
            bRight = b[half - mid - 1] if half - mid - 1 < len(b) else float("infinity")
            if aLeft > bRight:
                r = mid - 1
            elif aRight < bLeft:
                l = mid + 1
            else:
                break
        if total % 2 == 0:
            return (max(bLeft, aLeft) + min(bRight, aRight)) / 2
        else:
            return min(bRight, aRight)



        