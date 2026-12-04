"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""


"""
-Iterate through the linked list and for each Node, create a newNode and put the original node to new node mapping indictionary
-Then iterate the second time, now connecting them with the next and randomm pointers
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(-1000)
        copyTail = dummy
        tail = head
        myMap = {}

        #create nodes and add them to the diction
        while tail:
            myMap[tail] = Node(tail.val)
            tail = tail.next
        
        tail = head
        while tail:
            newNode = myMap.get(tail, None)
            newRandom = myMap.get(tail.random, None)
            newNext = myMap.get(tail.next, None)

            if newNode:
                newNode.random = newRandom
                newNode.next = newNext
            if copyTail:
                copyTail.next = newNode

            tail = tail.next
            copyTail = copyTail.next

        return dummy.next