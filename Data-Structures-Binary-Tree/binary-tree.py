class Node:
    '''
        A single BST node

           (data)
          🡧     🡦
       left     right
    '''

    def __init__(self, data):
        self.data = data

        # Left arrow connection
        # Starts by pointing to nothing
        self.leftNode = None

        # Right arrow connection
        # Starts by pointing to nothing
        self.rightNode = None


class BinarySearchTree:

    def __init__(self):

        # ROOT is the "top" of the tree
        # At the start, the tree is empty

        self.root = None

        '''
        ROOT
         🡣
        None
        '''

        # Keeps count of how many nodes exist in the tree
        self.numberOfNodes = 0

    def insert(self, data):

        print(f"Inserting {data}")

        # Create a brand new node object
        newNode = Node(data)

        # If the tree is empty...
        if self.root is None:

            # ROOT now points to the first node
            self.root = newNode

            '''
            ROOT
             🡣
            (newNode)
            '''

            self.numberOfNodes += 1

        else:

            # currentNode is like a moving explorer marker
            # It walks around the tree looking for the correct spot
            currentNode = self.root

            '''
            LEFT SIDE INSERT

                (data)
               🡧
            newNode
            '''

            '''
            RIGHT SIDE INSERT

                (data)
                     🡦
                    newNode
            '''

            # Keep looping until newNode gets connected somewhere
            while (currentNode.leftNode != newNode) and (currentNode.rightNode != newNode):

                # RIGHT PATH
                # Bigger numbers go RIGHT in a BST
                if newNode.data > currentNode.data:

                    # If the right arrow points to nothing...
                    if currentNode.rightNode is None:

                        # Connect the right arrow to newNode
                        currentNode.rightNode = newNode

                        '''
                        BEFORE

                        (9)
                           🡦
                          None

                        AFTER

                        (9)
                           🡦
                          (20)
                        '''

                    else:

                        # Move the explorer marker DOWN RIGHT
                        currentNode = currentNode.rightNode

                        # Loop restarts from the new position

                # LEFT PATH
                # Smaller numbers go LEFT in a BST
                elif newNode.data < currentNode.data:

                    # If the left arrow points to nothing...
                    if currentNode.leftNode is None:

                        # Connect left arrow to newNode
                        currentNode.leftNode = newNode

                        '''
                        BEFORE

                            (9)
                           🡧
                        None

                        AFTER

                            (9)
                           🡧
                          (4)
                        '''

                    else:

                        # Move explorer marker DOWN LEFT
                        currentNode = currentNode.leftNode

                        # Loop restarts again

            self.numberOfNodes += 1
            return

    def search(self, target):

        print(f"Searching for {target}: ", end='')

        # Empty tree check
        if self.root is None:
            return "Tree Is Empty"

        else:

            # Start searching from ROOT
            currentNode = self.root

            '''
            Example BST

                    (9)
                   🡧   🡦
                 (4)   (20)
            '''

            while True:  # The program wants to keep searching forever until: It finds the target OR gives up

                # If we walked all the way down to nothing,
                # the target does not exist
                if currentNode is None:
                    return "Not Found"

                # Target found!
                if currentNode.data == target:
                    return "Found"

                # If target is smaller,
                # move LEFT
                elif currentNode.data > target:

                    '''
                    Example:

                    currentNode = 9
                    target = 4

                    Since 4 is smaller than 9,
                    travel LEFT
                    '''

                    currentNode = currentNode.leftNode

                # If target is bigger,
                # move RIGHT
                elif currentNode.data < target:

                    '''
                    Example:

                    currentNode = 9
                    target = 20

                    Since 20 is bigger than 9,
                    travel RIGHT
                    '''

                    currentNode = currentNode.rightNode

    def remove(self, target):

        print(f"Removing {target}")

        # Empty tree check
        if self.root is None:
            return "Tree Is Empty"

        # currentNode searches for the target node
        currentNode = self.root  # Removal searching starts at the ROOT

        # parentNode follows one step behind currentNode
        # Think of parentNode as the "parent helper"
        parentNode = None  # Because while moving through the tree, the program must remember the parent node too.

        '''
        Example movement:

              parentNode
                   🡣
                  (9)
                     🡦
                    (20)
                      🡦
                 currentNode
                      🡣
                    (170)
        '''

        # Keep searching while currentNode points to a real node
        while currentNode is not None:

            # Target is smaller -> go LEFT
            if currentNode.data > target:

                # parentNode stays behind
                parentNode = currentNode  # Because before moving, the current node becomes the "parent helper."

                # currentNode moves down LEFT
                currentNode = currentNode.leftNode  # Because the search moves LEFT

            # Target is bigger -> go RIGHT
            elif currentNode.data < target:

                parentNode = currentNode  # Because before moving, the current node becomes the "parent helper."

                currentNode = currentNode.rightNode  # Because the search moves RIGHT

            # TARGET FOUND
            else:

                '''
                POSSIBLE TARGET SHAPES
                '''

                # LEFT CHILD ONLY
                '''
                    (target)
                   🡧       🡦
                {child}     None
                '''

                # RIGHT CHILD ONLY
                '''
                    (target)
                   🡧       🡦
                None        {child}
                '''

                # NO CHILDREN (leaf node)
                '''
                    (target)
                   🡧       🡦
                None        None
                '''

                # TWO CHILDREN
                '''
                    (target)
                   🡧       🡦
                {child}     {child}
                '''

                # -----------------------------
                # CASE 1:
                # TARGET HAS NO CHILDREN
                # -----------------------------

                if currentNode.leftNode is None and currentNode.rightNode is None:

                    '''
                    BEFORE

                        parent
                          🡦
                        (target)

                    AFTER

                        parent
                          🡦
                         None
                    '''

                    # If deleting ROOT itself
                    if parentNode is None:

                        self.root = None
                        return

                    # Remove LEFT connection
                    if parentNode.data > currentNode.data:  # Because the program
                        # checks: "Was the target on the LEFT side?"

                        parentNode.leftNode = None  # Because the parent must stop pointing to the deleted node
                        return

                    # Remove RIGHT connection
                    else:

                        parentNode.rightNode = None  # Because the target was on the RIGHT side, so the right arrow
                        # must be removed
                        return

                # -----------------------------
                # CASE 2:
                # TARGET HAS LEFT CHILD ONLY
                # -----------------------------

                elif currentNode.rightNode is None:

                    '''
                    BEFORE

                        parent
                          🡦
                       (target)
                       🡧
                    (child)

                    AFTER

                        parent
                          🡦
                        (child)
                    '''

                    # Removing ROOT
                    if parentNode is None:

                        # Left child becomes new ROOT
                        self.root = currentNode.leftNode
                        return

                    else:

                        # Target was LEFT child
                        if parentNode.data > currentNode.data:

                            parentNode.leftNode = currentNode.leftNode  # Because the parent must reconnect directly
                            # to the child. The deleted node gets skipped over.
                            return

                        # Target was RIGHT child
                        else:

                            parentNode.rightNode = currentNode.leftNode  # Because the target was on the RIGHT side, so
                            # the parent’s right arrow must reconnect to the child
                            return

                # -----------------------------
                # CASE 3:
                # TARGET HAS RIGHT CHILD ONLY
                # -----------------------------

                elif currentNode.leftNode is None:

                    '''
                    BEFORE

                        parent
                          🡦
                       (target)
                           🡦
                          (child)

                    AFTER

                        parent
                          🡦
                         (child)
                    '''

                    # Removing ROOT
                    if parentNode is None:

                        self.root = currentNode.rightNode  # Because the right child becomes the new root
                        return

                    else:

                        # Target was LEFT child
                        if parentNode.data > currentNode.data:

                            parentNode.leftNode = currentNode.rightNode  # Because the parent reconnects around the
                            # deleted node
                            return

                        # Target was RIGHT child
                        else:

                            parentNode.rightNode = currentNode.rightNode  # Because the deleted node was on the
                            # RIGHT side
                            return

                # -----------------------------
                # CASE 4:
                # TARGET HAS TWO CHILDREN
                # -----------------------------

                elif currentNode.leftNode is not None and currentNode.rightNode is not None:  # Because this checks the
                # HARDEST delete case: "Does the node have TWO children?"

                    '''
                    HARD MODE DELETE 😄

                    We cannot simply erase the node,
                    or the tree shape breaks.

                    So we find a replacement node.

                    RULE:
                    Use the LEFTMOST node
                    from the RIGHT subtree.
                    '''

                    '''
                          (target)
                              🡦
                             (20)
                             🡧
                           (15)

                    Here:
                    15 becomes the replacement
                    '''

                    # Start at RIGHT child
                    delNode = currentNode.rightNode  # Because replacement searching begins in the RIGHT subtree

                    # Parent helper for delNode
                    delNodeParent = currentNode.rightNode  # Because the replacement finder also needs a parent helper

                    '''
                    delNode walks LEFT LEFT LEFT
                    until it cannot go anymore.
                    '''

                    while delNode.leftNode is not None:
                    # Because the algorithm wants the LEFTMOST node.
                    # The leftmost node is the smallest value in the right subtree

                        # Parent follows behind
                        delNodeParent = delNode  # Because the parent helper follows behind while walking

                        # Move LEFT
                        delNode = delNode.leftNode  # Because the search keeps moving LEFT

                    '''
                    delNode is now:
                    the LEFTMOST node
                    of the RIGHT subtree

                    This node is always a safe replacement.
                    '''

                    # Copy replacement number
                    # into the target node
                    currentNode.data = delNode.data  # Because instead of deleting the target directly,
                    # the program copies the replacement value into it. This keeps the tree shape safe.

                    '''
                    Example:

                    BEFORE

                        (9)
                           🡦
                          (20)
                          🡧
                        (15)

                    AFTER COPYING

                        (15)
                           🡦
                          (20)
                          🡧
                        (15)

                    Now we must remove
                    the OLD 15 node below.
                    '''

                    # If replacement node was directly beside target
                    if delNode == delNodeParent:  # Because sometimes the replacement node is immediately beside the
                    # target. This special case needs different reconnection logic

                        currentNode.rightNode = delNode.rightNode  # Because the replacement node is removed,
                        # and its right subtree gets connected upward
                        return

                    # If replacement node has NO right child
                    if delNode.rightNode is None:

                        delNodeParent.leftNode = None  # Because the replacement node gets removed cleanly
                        return

                    else:

                        '''
                        If replacement node has a RIGHT subtree,
                        connect it upward so the tree stays connected.
                        '''

                        delNodeParent.leftNode = delNode.rightNode  # Because if the replacement node HAS a right child,
                        # that child must stay connected to the tree
                        return

        return "Not Found"


# -----------------------------
# TESTING
# -----------------------------

bst = BinarySearchTree()

bst.insert(9)
bst.insert(4)
bst.insert(6)
bst.insert(20)
bst.insert(170)
bst.insert(15)
bst.insert(1)

print(bst.search(170))
print(bst.search(4))

bst.remove(4)

print(bst.search(4))