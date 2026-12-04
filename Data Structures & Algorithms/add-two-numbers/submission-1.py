# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


"""
Understand:
-Lets have two pointers for l1 and l1
-Let carry = 0 and be our carry variable
-Lets have a dummy node and tail as its pointer
- while l1 or l2:
    if l1 and l2:
        total = (l1 + l2 + carry) % 10
        carry = (l1 + l2 + carry) // 10
    elif l1:
        total = (l1  + carry) % 10
        carry = (l1  + carry) // 10
    else:
        total = (l2 + carry) % 10
        carry = (l2 + carry) // 10

    create NewNode(total)
    tail.next = newNode
    tail = tail.next
if carry:
    create NewNode(carry)
    tail.next = newNode
    tail = tail.next

return dummy.next



"""
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        dummy = tail = ListNode()
        while l1 or l2:
            if l1 and l2:
                total = (l1.val + l2.val + carry) % 10
                carry = (l1.val + l2.val + carry) // 10
            elif l1:
                total = (l1.val + carry) % 10
                carry = (l1.val + carry) // 10
            else:
                total = (l2.val + carry) % 10
                carry = (l2.val + carry) // 10
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
            newNode = ListNode(total)
            tail.next = newNode
            tail = tail.next
        if carry:
            newNode = ListNode(carry)
            tail.next = newNode
        return dummy.next

        