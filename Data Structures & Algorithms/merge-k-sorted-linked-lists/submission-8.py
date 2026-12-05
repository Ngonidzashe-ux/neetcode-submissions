# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

"""
Understand:
Given multiple linked lists, merge them together into one list

Plan:
I know how to merge 2 lists
if not lists:
    return None

if len(lists) == 1:
    return lists[0]


create a new list where dummy = tail = ListNode()
for each list in lists:
    merge it with the dummy list
    return the new merged list
    store it in dummy


"""
class Solution:  
    def merge2Lists(self, list1, list2):
        if not list1:
            return list2
        if not list2:
            return list1

        dummy = tail = ListNode()
        while list1 and list2:
            temp1 = list1.next
            temp2 = list2.next
            if list1.val <= list2.val:
                tail.next = list1
                list1 = temp1
            else:
                tail.next = list2
                list2 = temp2
            tail = tail.next
        if list1:
            tail.next = list1
        if list2:
            tail.next = list2
        return dummy.next
            

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        if len(lists) == 1:
            return lists[0]

        while len(lists) > 1:
            mergedLists = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if (i + 1) < len(lists) else None
                result = self.merge2Lists(l1, l2)
                mergedLists.append(result)
            lists = mergedLists
            

        return lists[0]

        