"""
Least Recently Used
This means that we need a way to track the least recently used element



GET:
if the key does not exist, return -1
if the key exists, update that key as recently used
Return the corresponding value.

O(1) needs a hashmap here, so we can have a key to value dictionary
But how do we store the recently used

PUT
if the key exists, update the value
if the key does not exist and the cache is full:
    Then remove the lru key
Then add the new key and value
Then make that key the mostly recently used


We need access to the value in O(1)
We need access to the LRU key in O(1)
We need to update the most recently used key in O(1)


We can have a linked list
head = LRU
tail = MRU


Put:
if key not in dict:
    Create a node that has the value
    Create a dict entry with key:node pairing
    add the node to the tail
if key in dict:
    access its node and update its value
    Then have to remove it from whereever it is and add it to the tail
    To do this, we need to know its previous node, so that we can be like node.prev = node.next
    But without easy way to know it, we might have to do some searching 
    Because of this, we have to use a double linked list.
    LRU on the left, MRU on the right

"""

class ListNode:
    def __init__(self, key, val, next = None, prev = None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.length = 0
        self.lru = ListNode(-1, -1)
        self.mru = ListNode(-1, -1)
        self.lru.next = self.mru
        self.mru.prev = self.lru
        self.cache = {}

    def moveNode(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

        temp = self.mru.prev
        self.mru.prev = node

        temp.next = node
        node.prev = temp
        node.next = self.mru

    
    def removeNode(self):
        del self.cache[self.lru.next.key]
        self.lru.next = self.lru.next.next
        self.lru.next.prev = self.lru
        
    """
    if key not in the cache, return -1
    let node = self.cache[key]
    
    Remove node from its current position by:
        node.prev.next = node.next
        node.next.prev = node.prev

    Add node to the mru position
        temp = self.mru.prev
        self.mru.prev = node

    Connect the new node with the one that was mru
        temp.next = node
        node.prev = temp
    
    Return the node.val
    
    """
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        print("huh")
        if not self.mru.prev == node:
            self.moveNode(node)
        return node.val
    
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.moveNode(node)
        else:
            if self.length == self.capacity:
                self.removeNode()
            else:
                self.length+=1

            node = ListNode(key, value)
            self.cache[key] = node
            temp = self.mru.prev
            self.mru.prev = node

            temp.next = node
            node.prev = temp
            node.next = self.mru


        
