# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        dummy = ListNode()
        prev, current = None, head
        while current:
            #Store the next node so we know where to carry on with reversing
            temp = current.next

            #Reverse the current node
            current.next = prev

            #Mark the current as previous for the next reversal
            prev = current

            #Move on to the next node
            current = temp
    
        return prev
        
        