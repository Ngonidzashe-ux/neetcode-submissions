# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


"""
if not head:
    return head

Create a new linked list that is a reverse of the given linked list
Then merge the two lists by alternating between the nodes to choose starting with the orginal one.

6 5 4 3 2 1 0
0 1 2 3 4 5 6


Plan:
Divide the linked list into two halves by doing the following:
    let slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    #head of the second list
    head2 = slow.next

    #cut the second list from the first list
    slow.next = None

Reverse head2 by doing the following by calling another function
    let prev, current = None, head
    while current:
        temp = current.next
        current.next = prev
        prev = current
        current = temp
    return prev

newHead = reverseList(head2)

#Now merge the two lists without creating a new list since we are not returning the head.
If we were returning head, then maybe we could have just created a new list and return the new head. So we have to make the changes in place


0 1 2 3
6 5 4

let current = head so that we still can access head
while current:
    store the remaining elements - temp = current.next
    store the remaining elements - newTemp = newHead.next

    connect newHead
    if newHead:
        current.next = newHead
    if temp:
        current.next.next = temp
    newHead = newTemp
    current = temp
"""
class Solution:
    def reverseList(self, head):
        if not head:
            return head
        prev, current = None, head
        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        return prev
#2, 4 and 8 ,6
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return head
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        head2 = slow.next
        slow.next = None

        newHead = self.reverseList(head2)

        current = head
        #2, 4 and 8 ,6

        while newHead:
            #store the next in line for both lists
            temp1 = current.next
            temp2 = newHead.next

            #Append the top of head2 to current tail
            #Append the top of head to current tail

            current.next = newHead
            current.next.next = temp1


            newHead = temp2
            current = temp1

       
        