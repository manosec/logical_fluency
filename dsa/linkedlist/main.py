class Node():
    def __init__(self, data):
        self.data = data
        self.next = None
        
a = Node(10)
b = Node(20)

class LinkedList():
    def __init__(self):
        self.head = None
        
    def append(self, data):
        new_data = Node(data)
        if not self.head:
            self.head = new_data
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_data
    
    def display(self):
        current = self.head
        while current:
            print(f"{current.data} ->")
            current = current.next
        print("None")
    
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def delete(self, data):
        current = self.head
        
        #Handling when trying to remove head data
        if current and current.data == data:
            self.head = current.next
            return
        
        #Search and delete the data inside a link
        prev = None
        
        while current and current.data != data:
            prev  = current
            current = current.next

        if not current:
            print("No data found")
            return

        prev.next = current.next

    def search(self, data):
        current = self.head
        position = 0
        
        while current:
            if current.data == data:
                print(f"{data} found at the {position} position")
                return
            else:
                current = current.next
                position += 1
        
        print(f"{data} not found")
        return
    
    def reverse(self):
        prev = None
        current = self.head
    
        while current:
            next_node = current.next
            current.next = prev 
            prev = current
            current = next_node
            
        self.head = prev
    
list = LinkedList()
list.append(1)
list.append(2)
list.append(3)
list.display()
list.prepend(0)
list.display()
list.prepend(-1)
list.display()
list.delete(0)
list.display()
list.delete(100)
list.search(3)