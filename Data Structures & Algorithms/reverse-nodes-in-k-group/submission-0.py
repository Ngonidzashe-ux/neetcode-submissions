# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


"""
Maintain a prev pointer = None
Maintain two pointers slow and fast.
Let slow = beginning
Increment fast until its at kth node

if fast is None:
    if prev:
        prev.next = slow
    else:


else:
    store the next node i.e fast.next
    then cut the nodes at the fast node.
    Then reverse the node from slow to fast
    if prev is not None:
        then prev.next = head of newly reversed list
        then prev = tail of the newly reversed list
    

- Create a new list:
    - dummy = tail = ListNode()
    -num = k
- Maintain slow and fast pointers on the original list 
    slow, fast = head, head
- While fast:
    -While k - 1 and fast:
        -fast = fast.next
        -k=-1
    if not fast:
        tail.next = slow
    k=num
    temp = fast.next
    fast.next = None
    newHead = self.reverseList(slow)
    tail.next = newHead
    slow = temp
    fast = temp



"""
class Solution:
    def reverseList(self, head):
        if not head:
            return None
        prev, current = None, head
        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        return [prev, head]
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = tail = ListNode()
        num = k
        slow, fast = head, head
        while fast:
            #Move the fast pointer so it points to the kth node in the group
            while (k - 1 and fast):
                fast = fast.next
                k-=1
            #If less than k nodes were left, then connect the tail of the new list to the unchanged group and return the nest list
            if not fast:
                tail.next = slow
                return dummy.next
            
            #Reset k for the next group
            k = num

            #Store the starting point for the next group and cut it off from the group we need to reverse.
            temp = fast.next
            fast.next = None

            #Reverse the current group
            newHead, newTail = self.reverseList(slow)

            #Connect the resulting list to the new list
            tail.next = newHead

            #Increment tail to be at the new tail
            tail = newTail

            #Let slow and start be at the beginning of the new list
            slow = temp
            fast = temp
        return dummy.next

        