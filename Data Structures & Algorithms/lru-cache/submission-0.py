class Node:
    def __init__(self,key,value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node(-1,-1)
        self.tail = Node(-1,-1)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def removeNode(self,node):
        nextNode= node.next
        prevNode = node.prev
        prevNode.next = nextNode
        nextNode.prev = prevNode
    
    def InsertAfterHead(self,node):
        nextNode = self.head.next
        node.next = nextNode
        node.prev = self.head
        self.head.next = node
        nextNode.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.removeNode(node)
        self.InsertAfterHead(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.removeNode(node)
        node = Node(key,value)
        self.cache[key] = node
        self.InsertAfterHead(node)
        if len(self.cache) > self.capacity:
            lruNode = self.tail.prev
            self.removeNode(lruNode)
            del self.cache[lruNode.key]
