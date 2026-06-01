class Node:
    def __init__(self, data):
        self.data = data
        self.nextNode = None  # nextNode start off as None | nextNode points rightwards =>


"""
{one}=> {two}=> {three}
⬆first           last⬆
"""


class Queue:
    def __init__(self):
        self.first = None
        self.last = None
        """
        {none}=> {none}
        ⬆first   last⬆
        """
        self.length = 0

    def peek(self):
        """
        {one}=> {two}=> {three}
        ⬆first           last⬆
        """
        if self.first is None:  # FIX: prevent crashing on empty queue
            print("Queue Empty")
            return None

        return self.first.data  # Return data from the front of the line

    def enqueue(self, data):  # Enter the line
        newNode = Node(data)

        if self.last is None:  # Empty queue
            self.last = newNode
            self.first = self.last
            """
                 {one}
            first⬆   ⬆last
            """
            self.length += 1
            return

        else:
            # BEFORE
            """
            {one}=> {two}           {three}
            ⬆first  last⬆
            """
            self.last.nextNode = newNode  # The last node's right arrow points to newNode
            # AFTER
            """
            {one}=> {two}====> {three}
            ⬆first  last⬆
            """

            # BEFORE
            """
            {one}=> {two}====> {three}
            ⬆first  last⬆
            """
            self.last = newNode  # LAST points to recently added node
            # AFTER
            """
            {one}=> {two}=> {three}
            ⬆first           last⬆
            """

            self.length += 1

    def dequeue(self):  # Exit the line
        if self.first is None:  # FIX: correct emptiness check
            print("Queue Empty")
            return

        if self.first == self.last:  # FIRST and LAST point to same single node
            """
                 {one}
            first⬆   ⬆last
            """
            self.first = None  # FIX: clear front pointer
            self.last = None   # FIX: clear rear pointer
            self.length -= 1
            return

        # BEFORE
        """
        {one}=> {two}=> {three}
        ⬆first           last⬆
        """

        self.first = self.first.nextNode  # Set FIRST to next node in line

        # AFTER
        """
        {one}=> {two}=> {three}
                 ⬆first  last⬆
        """

        # AFTER PART 2
        """
        {two}=> {three}
         ⬆first  last⬆
        """

        self.length -= 1

    def printQueue(self):
        if self.length == 0:
            print("Queue Empty")
            return

        else:
            print("FIRST: ", end='')
            currentPointer = self.first  # Marker that starts at FIRST

            while currentPointer is not None:
                if currentPointer.nextNode is None:  # Only one node OR last node
                    print(currentPointer.data)
                else:
                    print(f"{currentPointer.data}->", end='')

                currentPointer = currentPointer.nextNode  # Travel along the node arrows

            return


myQueue = Queue()
myQueue.enqueue("This")
myQueue.enqueue("is")
myQueue.enqueue("a")
myQueue.enqueue("Queue")
myQueue.printQueue()

print(myQueue.peek())

myQueue.dequeue()
myQueue.dequeue()
myQueue.printQueue()

myQueue.dequeue()
myQueue.dequeue()
myQueue.printQueue()