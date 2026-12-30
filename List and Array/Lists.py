
class Node:

    def __init__(self , v = None):
        self.value = v
        self.next = None
        

    def isempty(self):
        return self.value == None

    def append(self,v):
        if self.isempty():
            self.value = v
        elif self.next == None:
            self.next= Node(v)
        else:
            self.next.append(v)
    
    # Insert at beginning
    def insert(self,v):
        if self.isempty():
            self.value = v

        newnode = Node(v)

        (self.value , newnode.value) = (newnode.value,self.value)

        (self.next,newnode.next) = (newnode,self)

    def delete(self,v):
        if self.isempty():
            return

        if self.value == v and self.next != None:
            self.value = self.next.value
            self.next = self.next.next
            return
        else:
            if self.next != None:
                self.next.delete(v)
                if self.next.value == None:
                    self.next = None


l1 = Node()
l2 = Node(5)
print(l1.isempty())
print(l2.isempty())

l1.append(6)
print(l1.isempty())
