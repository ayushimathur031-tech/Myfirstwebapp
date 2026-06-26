class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None

    def insert_at_beginning(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node

    def insert_at_end(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node 

    def insert_at_position(self,pos,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        temp=self.head
        while pos>1:
            temp=temp.next
            pos=pos-1
        new_node.next = temp.next
        temp.next=new_node
        new_node.prev=temp
        
    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end=" ->  ")
            temp=temp.next
        print(" None ")

    def delete_from_beginning(self):
        temp=self.head
        self.head=self.head.next
        self.head.prev=temp

    def delete_from_end(self):
        temp=self.head
        x=temp
        while x.next:
            temp=x
            x=x.next
        temp.next=None
        self.head.prev=temp

    def delete_from_position(self,pos):
        temp=self.head
        while pos>1:
             temp=temp.next
             pos=pos-1
        temp.next=temp.next.next
        self.head.prev=temp
mylist=LinkedList()
while True:
    print(" 1. Insertion at beginning")
    print(" 2. Insertion at end ")
    print(" 3. Insertion at position:")
    print(" 4. To print linked list ")
    print(" 5. Deletion at Beginning:")
    print("6. Deletion at the end:")
    print("7. Deletion at position:")
    print(" 0. To exit ")
    ch=int(input("Enter the choice:"))
    if ch==1:
        num=int(input("Enter any data item:"))
        mylist.insert_at_beginning(num)
    elif ch==2:
        num=int(input("Enter any data item:"))
        mylist.insert_at_end(num)
    elif  ch==3:
        pos=int(input("Enter the position"))
        num=int(input("Enter any data item:"))
        mylist.insert_at_position(pos,num)
    elif ch==4:
        mylist.display()
    elif ch==5:
         mylist.delete_from_beginning()
    elif ch==6:
        mylist.delete_from_end()
    elif ch==7:
        pos=int(input("Enter the position:"))
        mylist.delete_from_position(pos)
    elif ch==0:
        print("THE END")
    else:
        print("INVALID CHOICE")
        
