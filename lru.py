class NOde:
    def __init__(self,key,value):
        self.key=key
        self.value=value
        self.prev=self.next=None

class LRUCache:
    def __init__(self,capacity):
        self.cap=capacity
        self.cache={}
        self.left=NOde(0,0)
        self.right=NOde(0,0)
        self.left.next=self.right
        self.right.prev=self.left


    def remove(self,node):
        node.prev.next=node.next
        node.next.prev=node.prev

    def insert(self,node):
        prev=self.right.prev
        prev.next=self.right.prev=node
        node.prev=prev
        node.next=self.right

    def get(self,key):
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        return-1
    def put(self,key,value):
        if key in self.cache:
            self.remove(self.cache[key])
            self.cache[key]=NOde(key,value)
            self.insert(self.cache[key])

        if len(self.cache)>self.cap:
            LRU=self.left.next
            self.remove(LRU)
            del self.cache[LRU,key]





