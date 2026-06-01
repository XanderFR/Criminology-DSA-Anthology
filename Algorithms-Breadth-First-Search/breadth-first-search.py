from collections import deque  # The program needs a special fast waiting line called a deque


class Node:
    """
        (data)
       🡧     🡦
    """

    def __init__(self, data):
        self.data = data

        # Receiver for downward-left arrow
        self.leftNode = None

        # Receiver for downward-right arrow
        self.rightNode = None


class BinarySearchTree:

    def __init__(self):

        self.root = None

        '''
        ROOT
         🡣
        None
        '''

        self.numberOfNodes = 0

    # =========================================================
    # INSERT
    # =========================================================

    def insert(self, data):

        print(f"Inserting {data}")

        newNode = Node(data)

        # Empty tree
        if self.root is None:

            self.root = newNode

            '''
            ROOT
             🡣
            (newNode)
            '''

            self.numberOfNodes += 1
            return

        # currentNode acts like a movable marker
        # traveling downward through the BST
        currentNode = self.root  # We need a "traveler" that walks through the tree looking for the correct spot
        # currentNode is like a finger pointing at nodes

        while True:  # We want to keep searching forever until we find the right spot

            # RIGHT PATH
            if newNode.data > currentNode.data:

                # Empty receiver found
                if currentNode.rightNode is None:

                    currentNode.rightNode = newNode

                    '''
                        (currentNode)
                               🡦
                            (newNode)
                    '''

                    self.numberOfNodes += 1
                    return

                # Continue traveling right
                currentNode = currentNode.rightNode

            # LEFT PATH
            elif newNode.data < currentNode.data:

                # Empty receiver found
                if currentNode.leftNode is None:

                    currentNode.leftNode = newNode

                    '''
                            (currentNode)
                               🡧
                        (newNode)
                    '''

                    self.numberOfNodes += 1
                    return

                # Continue traveling left
                currentNode = currentNode.leftNode

            # DUPLICATE VALUE
            else:
                print(f"{data} already exists in tree")
                return

    # =========================================================
    # BREADTH FIRST SEARCH
    # =========================================================

    def breadthFirstSearch(self):

        """
                  {9}
               🡧      🡦
            {4}         {20}
          🡧   🡦        🡧   🡦
        {1}   {6}   {15}    {170}
        """

        # BFS explores HORIZONTALLY level by level

        '''
        LEVEL 1
            {9}

        LEVEL 2
          {4} {20}

        LEVEL 3
        {1} {6} {15} {170}
        '''

        currentNode = self.root  # BFS always starts at the root

        if currentNode is None:
            return "Tree is empty"

        '''
        BFS RESULT

        Stores nodes in the exact order
        they were visited.
        '''

        BFSResult = []  # We need somewhere to store the visited numbers

        '''
        QUEUE

        Queue acts like a waiting line.

        First node added
        = first node removed

        FIFO
        First In First Out
        '''

        queue = deque()  # Without a queue, BFS cannot work properly

        '''
        Queue starts with ROOT first

            queue = [9]
        '''

        queue.append(currentNode)

        while len(queue) > 0:  # We should keep working while nodes are still waiting in line

            '''
            popleft() removes from the FRONT
            of the queue.

            FRONT -> [9, 4, 20] <- BACK

            currentNode becomes 9
            queue becomes [4, 20]
            '''

            currentNode = queue.popleft()

            '''
            VISIT NODE

            Once removed from queue,
            currentNode becomes the
            active node being explored.
            '''

            BFSResult.append(currentNode.data)  # Once we visit a node, we save its value

            '''
            CHILDREN GET ADDED TO BACK
            OF THE QUEUE

            This creates the horizontal
            left-to-right traversal effect.
            '''

            # LEFT CHILD
            if currentNode.leftNode:  # We check whether a left child exists

                queue.append(currentNode.leftNode)  # Left children must wait their turn in the queue

                '''
                Example:

                    currentNode = 9

                    queue before = []
                    queue after  = [4]
                '''

            # RIGHT CHILD
            if currentNode.rightNode:  # We check whether a right child exists

                queue.append(currentNode.rightNode)  # Right children also need to wait in line

                '''
                queue before = [4]
                queue after  = [4, 20]
                '''

            '''
            Cycle repeats.

            Queue continuously stores
            the NEXT nodes waiting
            to be explored.
            '''

        return BFSResult

    # =========================================================
    # RECURSIVE BFS
    # =========================================================

    '''
    Recursive BFS is unusual compared to DFS.

    DFS naturally uses recursion because trees
    themselves are recursive structures.

    BFS does NOT naturally recurse.

    BFS depends on a queue.

    Recursion here simply repeats the queue process.
    '''

    def RecursiveBFS(self, queue, BFSList):

        '''
        BASE CASE

        Once queue becomes empty,
        there are no more nodes left
        waiting to be explored.
        '''

        if len(queue) == 0:  # Recursion needs a stopping condition
            return BFSList

        '''
        Remove FRONT node from queue

        FRONT -> [4, 20, 1] <- BACK
        '''

        currentNode = queue.popleft()  # We still remove nodes from the front, just like normal BFS

        '''
        VISIT currentNode
        '''

        BFSList.append(currentNode.data)  # We record the visited node

        '''
        Add children to BACK of queue
        '''

        if currentNode.leftNode:  # We check for a left child
            queue.append(currentNode.leftNode)  # Left children must be added to the waiting line

        if currentNode.rightNode:  # We check for a right child
            queue.append(currentNode.rightNode)  # Right children also join the waiting line

        '''
        RECURSION STEP

        Function calls itself again
        with updated queue state.

        Queue itself remembers
        which nodes still need visiting.
        '''

        return self.RecursiveBFS(queue, BFSList)  # recursion means: Do the same thing again. The updated queue keeps
        # the search moving forward.

    # =========================================================
    # HELPER METHOD
    # =========================================================

    '''
    Wrapper function so user does not
    manually build queue/list every time.
    '''

    def startRecursiveBFS(self):

        if self.root is None:
            return "Tree is empty"

        queue = deque()

        '''
        ROOT enters queue first
        '''

        queue.append(self.root)  # BFS always begins with the root

        return self.RecursiveBFS(queue, [])
        # Now everything is ready:
        # -queue
        # -empty result list
        # So recursive BFS can begin


# =========================================================
# TEST TREE
# =========================================================

bst = BinarySearchTree()

bst.insert(9)
bst.insert(4)
bst.insert(6)
bst.insert(20)
bst.insert(170)
bst.insert(15)
bst.insert(1)

print()

print(f"Breadth First Search => {bst.breadthFirstSearch()}")

print()

print(f"Recursive BFS => {bst.startRecursiveBFS()}")