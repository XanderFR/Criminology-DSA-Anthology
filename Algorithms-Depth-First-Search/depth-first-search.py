class Node:
    '''
        (data)
       🡧     🡦
    '''
    def __init__(self, data):
        self.data = data

        # The downward-left arrow receiver
        self.leftNode = None

        # The downward-right arrow receiver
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

    def insert(self, data):
        print(f"Inserting {data}")

        newNode = Node(data)

        # If ROOT points to nothing,
        # make ROOT point to the first node
        if self.root is None:
            self.root = newNode

            '''
            ROOT
             🡣
            (newNode)
            '''

            self.numberOfNodes += 1
            return

        # currentNode acts like a movable tree marker
        # attached to whatever node we are currently inspecting
        currentNode = self.root

        while True:  # This starts a loop that keeps repeating over and over until we find an empty spot to put our box

            # RIGHT PATH
            # newNode belongs somewhere on the right subtree
            if newNode.data > currentNode.data:

                # If the right arrow points to nothing,
                # attach newNode there
                if currentNode.rightNode is None:
                    currentNode.rightNode = newNode

                    '''
                        (currentNode)
                               🡦
                            (newNode)
                    '''

                    self.numberOfNodes += 1
                    return

                # Otherwise continue traveling downward right
                currentNode = currentNode.rightNode

            # LEFT PATH
            # newNode belongs somewhere on the left subtree
            elif newNode.data < currentNode.data:

                # If left arrow points to nothing,
                # attach newNode there
                if currentNode.leftNode is None:
                    currentNode.leftNode = newNode

                    '''
                            (currentNode)
                               🡧
                        (newNode)
                    '''

                    self.numberOfNodes += 1
                    return

                # Otherwise continue traveling downward left
                currentNode = currentNode.leftNode

            # DUPLICATE VALUE
            # BSTs usually ignore duplicates unless special handling exists
            else:
                print(f"{data} already exists in tree")
                return

    def search(self, target):
        print(f"Searching for {target}: ", end='')

        if self.root is None:
            return "Tree Is Empty"

        currentNode = self.root

        while currentNode is not None:

            # TARGET FOUND
            if currentNode.data == target:
                return "Found"

            # TARGET IS SMALLER
            # Travel down left arrow
            elif target < currentNode.data:
                currentNode = currentNode.leftNode

            # TARGET IS LARGER
            # Travel down right arrow
            else:
                currentNode = currentNode.rightNode

        # currentNode traveled all the way
        # down to a None receiver
        return "Not Found"

    def remove(self, target):
        print(f"Removing {target}")

        if self.root is None:
            return "Tree Is Empty"

        currentNode = self.root  # We start looking for the target box beginning at the very top root box.
        parentNode = None  # This keeps track of the parent box (the one directly above our current box). We start it at
        # None because the top box doesn't have a parent above it.

        '''
        parentNode follows currentNode from above.

                parentNode
                     🡣
                currentNode
        '''

        while currentNode is not None:  # This loop keeps us moving down the arrows to track down the box we want to
            # delete

            # TARGET IS SMALLER
            if target < currentNode.data:
                parentNode = currentNode
                currentNode = currentNode.leftNode

            # TARGET IS LARGER
            elif target > currentNode.data:
                parentNode = currentNode
                currentNode = currentNode.rightNode

            # TARGET FOUND
            else:

                '''
                POSSIBLE NODE SHAPES

                LEFT CHILD ONLY
                    (target)
                   🡧       🡦
                {child}     None


                RIGHT CHILD ONLY
                    (target)
                   🡧       🡦
                None        {child}


                LEAF NODE
                    (target)
                   🡧       🡦
                None        None


                TWO CHILDREN
                    (target)
                   🡧       🡦
                {child}     {child}
                '''

                # =====================================================
                # LEAF NODE
                # =====================================================

                if currentNode.leftNode is None and currentNode.rightNode is None:

                    # ROOT is the only node in the tree
                    if parentNode is None:
                        self.root = None
                        self.numberOfNodes -= 1
                        return

                    # Disconnect parent's left arrow
                    if parentNode.leftNode == currentNode:
                        parentNode.leftNode = None

                    # Disconnect parent's right arrow
                    else:
                        parentNode.rightNode = None

                    self.numberOfNodes -= 1
                    return

                # =====================================================
                # LEFT CHILD ONLY
                # =====================================================

                elif currentNode.rightNode is None:

                    # Target is ROOT
                    if parentNode is None:
                        self.root = currentNode.leftNode

                    # currentNode hangs from parent's left arrow
                    elif parentNode.leftNode == currentNode:
                        parentNode.leftNode = currentNode.leftNode

                    # currentNode hangs from parent's right arrow
                    else:
                        parentNode.rightNode = currentNode.leftNode

                    self.numberOfNodes -= 1
                    return

                # =====================================================
                # RIGHT CHILD ONLY
                # =====================================================

                elif currentNode.leftNode is None:

                    # Target is ROOT
                    if parentNode is None:
                        self.root = currentNode.rightNode

                    # currentNode hangs from parent's left arrow
                    elif parentNode.leftNode == currentNode:
                        parentNode.leftNode = currentNode.rightNode

                    # currentNode hangs from parent's right arrow
                    else:
                        parentNode.rightNode = currentNode.rightNode

                    self.numberOfNodes -= 1
                    return

                # =====================================================
                # TWO CHILDREN
                # =====================================================

                else:

                    '''
                    Find the LEFTMOST node
                    of the RIGHT SUBTREE.

                    That node is the next biggest value.

                                (target)
                                      🡦
                                    {20}
                                   🡧
                                {15}

                    {15} replaces target
                    '''

                    successorParent = currentNode  # We set up a helper variable to track the parent of the
                    # "replacement box" (the successor). We start it at our current box.
                    successor = currentNode.rightNode  # To find the perfect replacement toy, we step down to the right
                    # child first.

                    # Keep traveling left
                    # until no more left arrows exist
                    while successor.leftNode is not None:  # Then, we march all the way down to the left as far as we
                        # can go until there are no more left arrows. This finds the smallest toy that is still bigger than our target.
                        successorParent = successor  # We update our helper so it remembers who the parent of this
                        # replacement box is.
                        successor = successor.leftNode  # We keep sliding down left.

                    # Copy successor's data upward
                    currentNode.data = successor.data  # Identity theft! We copy the replacement toy's value and write
                    # it over our target box's value. The old target toy is now completely overwritten and gone!

                    '''
                    currentNode keeps its position,
                    but steals successor's data value
                    '''

                    # Successor was direct right child
                    if successorParent == currentNode:  # We now have to clean up the old replacement box below. This
                        # checks if the replacement box was the direct right child of our current box.
                        successorParent.rightNode = successor.rightNode  # We patch up the arrows by making the parent
                        # point to the replacement box's right child.

                    # Successor was deeper in subtree
                    else:  # If the replacement box was found deeper down the left side...
                        successorParent.leftNode = successor.rightNode  # We route the replacement parent's left arrow
                        # around the old replacement box.

                    self.numberOfNodes -= 1
                    return

        return "Not Found"

    # =========================================================
    # DEPTH FIRST SEARCH
    # =========================================================

    """
              {9}
           🡧      🡦
        {4}         {20}
      🡧   🡦        🡧   🡦
    {1}   {6}   {15}    {170}
    """

    #   InOrder   = [1, 4, 6, 9, 15, 20, 170]
    #   PreOrder  = [9, 4, 1, 6, 20, 15, 170]
    #   PostOrder = [1, 6, 4, 15, 170, 20, 9]

    # =========================================================
    # IN ORDER DFS
    # LEFT -> VISIT -> RIGHT
    # =========================================================

    def inOrderDFS(self, currentNode, DFSList):  # This is a traversal rule that says,
        # "Let's visit all boxes from smallest to largest numbers and put them in a list!"

        # Safety guard:
        # recursion eventually reaches None receivers
        if currentNode is None:
            return DFSList

        '''
        RECURSION DESCENDS DOWNWARD LEFT FIRST

                    (9)
                   🡧
                 (4)
                🡧
              (1)

        Once no more LEFT arrows exist,
        recursion begins unwinding backward.
        '''

        if currentNode.leftNode:  # It checks if there's a smaller box down on the left arrow.
            self.inOrderDFS(currentNode.leftNode, DFSList)  # If there is, it goes down left first because left boxes
            # have smaller numbers!

        '''
        APPEND HAPPENS IN THE MIDDLE

        LEFT finished first
        currentNode visited second
        RIGHT happens last
        '''

        DFSList.append(currentNode.data)  # After looking at the smaller things,
        # we add the current box's toy to our list.

        if currentNode.rightNode:  # It checks if there's a bigger box down on the right arrow.
            self.inOrderDFS(currentNode.rightNode, DFSList)  # It dives down right to process all the bigger numbers.

        return DFSList

    # =========================================================
    # PRE ORDER DFS
    # VISIT -> LEFT -> RIGHT
    # =========================================================

    def preOrderDFS(self, currentNode, DFSList):  # This is a rule that says, "Let's list the parent boxes first,
        # before we ever look at their children!" (Great for making a copy of the tree).

        if currentNode is None:  # Safety check to see if we reached an empty space.
            return DFSList

        '''
        APPEND HAPPENS IMMEDIATELY

        Parent nodes enter list
        before child nodes.
        '''

        DFSList.append(currentNode.data)  # We write down the current box's toy immediately before doing anything else!

        if currentNode.leftNode:  # Checks for a left branch child.
            self.preOrderDFS(currentNode.leftNode, DFSList)  # Recursively jumps down to read the left child branches.

        if currentNode.rightNode:  # Checks for a right branch child.
            self.preOrderDFS(currentNode.rightNode, DFSList)  # Recursively jumps down to read the right child branches.

        return DFSList

    # =========================================================
    # POST ORDER DFS
    # LEFT -> RIGHT -> VISIT
    # =========================================================

    def postOrderDFS(self, currentNode, DFSList):  # This is a rule that says, "Let's read all the children boxes first,
        # and only list the parent box at the very end!" (Great for deleting a whole tree from bottom to top).

        if currentNode is None:  # Safety check to see if we hit an empty space.
            return DFSList

        if currentNode.leftNode:  # Checks if a left child box exists.
            self.postOrderDFS(currentNode.leftNode, DFSList)  # Jumps down to look at all the kids on the left side
            # first.

        if currentNode.rightNode:  # Checks if a right child box exists.
            self.postOrderDFS(currentNode.rightNode, DFSList)  # Jumps down to look at all the kids on the right side
            # next.

        '''
        APPEND HAPPENS LAST

        Children fully finish first.

        Parent enters the list
        only after both subtrees complete.
        '''

        DFSList.append(currentNode.data)  # Now that both left and right children are done, we finally add the parent
        # box's toy to our list.

        return DFSList


# =========================================================
# TESTING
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

print(f"inOrderDFS  => {bst.inOrderDFS(bst.root, [])}")
print(f"preOrderDFS => {bst.preOrderDFS(bst.root, [])}")
print(f"postOrderDFS => {bst.postOrderDFS(bst.root, [])}")

print()

print(bst.search(15))
print(bst.search(999))

print()

bst.remove(20)

print(f"inOrderDFS after delete => {bst.inOrderDFS(bst.root, [])}")