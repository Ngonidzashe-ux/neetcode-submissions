# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


"""
Understand:
Brute Force
1. Maintain a counter = 1
2. Let current = head 
3. While current
    Update the counter
    Update current
Now we know the size of the array.
We want to remove the counter + 1 - n node.
Therefore do another while look with another counter and current
when you reach counter - n node, connect it to the next.next node and skip the one we want to remove
We would have to 




The other one, is that we can have two pointers seperated by n nodes
we have a dummy Node so we can handle the removal of first elements

dummy = ListNode()
dummy.next = head

slow, fast = dummy, head
while n:
    fast = fast.next
    n-=1

while fast:
    slow = slow.next
    fast = fast.next

slow.next = slow.next.next
return dummy.next
"""
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # dummy = ListNode()
        # dummy.next = head

        # size = 1
        # current = head
        # while current:
        #     size+=1
        #     current = current.next

        # position = size - n
        # current = dummy
        # counter = 0
        # while current:
        #     counter += 1
        #     if counter == position:
        #         current.next = current.next.next
        #         break
        #     current = current.next
        # return dummy.next

        dummy = ListNode()
        dummy.next = head

        slow, fast = dummy, head
        while n:
            fast = fast.next
            n-=1

        while fast:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        return dummy.next
        