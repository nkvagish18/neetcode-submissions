class Node:
    def __init__(self,key,value):
        self.key = key
        self.value = value
        self.cnt = 1
        self.prev = None
        self.next = None

class List:
    def __init__(self):
        self.size = 0
        self.head = Node(-1,-1)
        self.tail = Node(-1,-1)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def addFront(self,node):
        nextNode = self.head.next
        node.next = nextNode
        node.prev = self.head
        self.head.next = node
        nextNode.prev = node
        self.size += 1
    
    def removeNode(self,node):
        prevNode = node.prev
        nextNode = node.next
        prevNode.next = nextNode
        nextNode.prev = prevNode
        self.size -= 1
    
    def removeLast(self):
        if self.size == 0:
            return None
        node = self.tail.prev
        self.removeNode(node)
        return node

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.minFreq = 0
        self.KeyNode = {}
        self.freqList = {}
    
    def updateFreq(self,node):
        freq = node.cnt
        self.freqList[freq].removeNode(node)
        if self.freqList[freq].size == 0:
            del self.freqList[freq]
            if self.minFreq == freq:
                self.minFreq += 1
        node.cnt += 1
        if node.cnt not in self.freqList:
            self.freqList[node.cnt] = List()
        self.freqList[node.cnt].addFront(node)
    def get(self, key: int) -> int:
        if key not in self.KeyNode:
            return -1
        node = self.KeyNode[key]
        self.updateFreq(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        if key in self.KeyNode:
            node = self.KeyNode[key]
            node.value = value
            self.updateFreq(node)
            return
        if len(self.KeyNode) == self.capacity:
            lst = self.freqList[self.minFreq]
            node = lst.removeLast()
            del self.KeyNode[node.key]
        node = Node(key,value)
        self.KeyNode[key] = node
        if 1 not in self.freqList:
            self.freqList[1] = List()
        self.freqList[1].addFront(node)
        self.minFreq = 1


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)