class Node:
    def __init__(self, data):
        self.data = data
        self.nextNode = None
        self.previousNode = None
        '''
                          {self.data,
                          self.nextNode ==> next Node
        previous Node <== self.previousNode}
        '''


class DoublyLinkedList:
    def __init__(self):
        # Linked lists have two separate pointers / arrows
        self.head = None  # Pointer / arrow to the first node | Initialized to point to nothing
        self.tail = self.head  # Pointer / arrow to the last node | Points back to the head
        self.length = 0

    def append(self, data):
        newNode = Node(data)  # Prepare a new Node for the list
        if self.head is None:  # If the head arrow is pointing to nothing
            self.head = newNode  # HEAD => newNode
            self.tail = self.head  # Tail arrow points to head | HEAD <= TAIL
            self.length += 1  # Increased current LL node count by 1
            return
        else:
            newNode.previousNode = self.tail  # newNode's back arrow points to the node TAIL is pointing at
            # BEFORE: TAIL => last node in LL {self.data, self.nextNode =}=> None
            self.tail.nextNode = newNode  # Add extension node to the last node
            # AFTER: TAIL => 2nd to last node in LL {self.data, self.nextNode =}=> newNode

            # BEFORE: TAIL => 2nd to last node in LL {self.data, self.nextNode =}=> newNode
            self.tail = newNode  # Order tail pointer arrow to point to the node that was just recently added
            # AFTER: TAIL => last node in LL {self.data, self.nextNode =}=> None
            self.length += 1  # Increased current LL node count by 1
            return

    def prepend(self, data):
        newNode = Node(data)  # Prepare a new Node for the list
        if self.head is None:  # If the head arrow is pointing to nothing
            self.head = newNode  # HEAD => newNode
            self.tail = self.head  # Tail arrow points to head | HEAD <= TAIL
            self.length += 1  # Increased current LL node count by 1
            return
        else:
            # BEFORE: HEAD => first node in LL {self.data, self.nextNode =}=> 2nd Node
            newNode.nextNode = self.head  # The newNode points to the node on the receiving end of the HEAD arrow pointer
            # AFTER: newNode {self.data, self.nextNode =}=> HEAD => first node in LL

            self.head.previousNode = newNode  # The DLL's very first node's back arrow points to the newNode  {newNode} <= {HEAD}

            # BEFORE: newNode {self.data, self.nextNode =}=> HEAD => first node in LL
            self.head = newNode  # HEAD arrow pointer points to the newNode
            self.head.previousNode = None  # FIX: new head must not point backwards to old structure
            # AFTER: HEAD => newNode becomes 1st node in LL {self.data, self.nextNode =}=> 2nd node in LL (formerly 1st node)
            self.length += 1  # Increased current LL node count by 1
            return

    def printList(self):
        if self.head is None:
            print("Empty Doubly Linked List")
        else:
            currentNode = self.head  # currentNode is marker that focuses on HEAD or first node in LL
            while currentNode is not None:  # While loop that goes through all nodes until it reaches a None node
                print(currentNode.data, end="<=>")
                currentNode = currentNode.nextNode  # Marker goes to the next node in LL
        print("None")

    def insert(self, position, data):
        if position >= self.length:  # If you want to put new node outside the boundaries of the current LL
            if position > self.length:
                print("Position unavailable. Inserting at the end of the list")
            self.append(data)  # Use append function to add to end of list
            return
        elif position == 0:  # If user want to add to beginning of LL
            self.prepend(data)  # Use prepend function to add to start of LL
            return
        else:
            newNode = Node(data)
            currentNode = self.head  # currentNode is marker that focuses on HEAD or first node in LL
            for nodes in range(position - 1):  # For loop that goes to just before target position in LL
                currentNode = currentNode.nextNode  # currentNode marker travels along the chain of pointer arrows
            '''
            HEAD=>{A|=}<=>{B|=}<=======>{C|=}<=>{D|=}=>None
                             ↘↖{E|=}===↗↙
            '''
            # Once currentNode marker in between appropriate nodes
            newNode.previousNode = currentNode  # newNode's back arrow points to currentNode, the node before it
            newNode.nextNode = currentNode.nextNode  # newNode points forward to the next node in the chain
            # Nodes B and E both point to C, currentNode is Node B, newNode is Node E

            currentNode.nextNode = newNode  # currentNode points forward to newNode
            # Node B pointer arrow now goes to Node E instead of Node C

            if newNode.nextNode is not None:
                newNode.nextNode.previousNode = newNode  # FIX: safely reconnect forward node back link

            else:
                self.tail = newNode  # FIX: if inserted at the end, update tail

            self.length += 1

    def remove(self, position):
        if self.head is None:
            print("Linked List is empty")
            return

        # If removing the first node
        if position == 0:
            removedNode = self.head  # FIX: keep reference to node being removed
            self.head = self.head.nextNode  # Have HEAD point to the Node after the very first one

            if self.head is not None:
                self.head.previousNode = None  # FIX: new head must not point backwards

            if self.head is None:  # FIX: list became empty
                self.tail = None

            self.length -= 1  # Reduce length by 1
            return

        if position >= self.length:
            position = self.length - 1  # Make position the end of LL

        currentNode = self.head  # currentNode is marker that focuses on HEAD or first node in LL
        for i in range(position - 1):  # For loop that goes to just before target position in LL
            currentNode = currentNode.nextNode  # currentNode marker travels along the chain of pointer arrows

        # FIX: properly isolate node being removed
        removedNode = currentNode.nextNode

        currentNode.nextNode = removedNode.nextNode
        # If currentNode is Node B and removedNode is Node E, we bypass E

        '''
        HEAD=>{A|=}<=>{B|=}<X=>{E|=}<X=>{C|=}<=>{D|=}=>None
                          ↘↖===========↗↙
        '''

        if removedNode.nextNode is None:
            # FIX: removed last node, update tail
            self.tail = currentNode
        else:
            # FIX: reconnect backward pointer of next node
            removedNode.nextNode.previousNode = currentNode

        self.length -= 1
        return


dll = DoublyLinkedList()
dll.append(1)
dll.append(2)
dll.append(3)
dll.append(4)
dll.insert(2, 24)
dll.printList()
dll.remove(2)
dll.printList()