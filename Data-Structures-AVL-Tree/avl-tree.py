class Node:
    '''
        Every circle on the tree is a Node.

              (data)
             🡧     🡦
          left     right

        AVL Trees are special Binary Search Trees.
        They automatically keep themselves balanced
        so the tree does not become crooked or stretched.

        EXTRA THING AVL TREES STORE:
        ----------------------------
        height

        Height means:
        "How tall is the subtree underneath this node?"
    '''

    def __init__(self, data):
        self.data = data

        # Left arrow 🡧
        self.leftNode = None

        # Right arrow 🡦
        self.rightNode = None

        # AVL trees store height information
        # A brand new node starts at height 1
        #
        # Example:
        #
        #   (5)
        #
        # Height = 1 because it is only itself
        self.height = 1


class AVLTree:

    def __init__(self):

        # ROOT is the very top node of the tree
        self.root = None

        '''
        ROOT
         🡣
        None
        '''

        self.numberOfNodes = 0

    # ==========================================================
    # HEIGHT FUNCTIONS
    # ==========================================================

    def getHeight(self, node):

        '''
        This function asks:

        "How tall is this node's subtree?"

        Example:

                (9)
               🡧   🡦
             (4)   (20)

        Height = 2
        '''

        # None means no node exists
        # Empty space has height 0
        if node is None:
            return 0

        return node.height

    def getBalance(self, node):

        '''
        AVL trees must stay balanced.

        BALANCE FACTOR =
            left height - right height

        Example:

                  (9)
                 🡧   🡦
               (4)   (20)

        Left height = 1
        Right height = 1

        Balance Factor = 0
        PERFECTLY BALANCED
        '''

        if node is None:
            return 0

        return self.getHeight(node.leftNode) - self.getHeight(node.rightNode)

    # ==========================================================
    # ROTATIONS
    # ==========================================================

    '''
    Rotations are little tree twists.

    AVL trees use rotations to fix crooked trees.

    Imagine grabbing a branch and spinning it slightly
    so the tree becomes balanced again.
    '''

    def rightRotate(self, doomedNode):  # It creates a function to fix a tree that is leaning too far left

        '''
        RIGHT ROTATION

                doomedNode
                (30)
               🡧
            (20)
           🡧
        (10)

        becomes:

               (20)
              🡧   🡦
           (10)  (30)

        '''

        # Grab doomedNode's left child
        newRoot = doomedNode.leftNode  # It picks the left child to become the new top of this subtree

        # Store the subtree that will get moved
        movedSubtree = newRoot.rightNode  # It saves a small part of the tree that would otherwise get lost

        # Rotation happens here
        newRoot.rightNode = doomedNode  # It moves the old root down to the right
        doomedNode.leftNode = movedSubtree  # It reconnects the saved subtree so nothing breaks

        # Update heights after reshaping the tree
        doomedNode.height = 1 + max(
            self.getHeight(doomedNode.leftNode),
            self.getHeight(doomedNode.rightNode)
        )

        newRoot.height = 1 + max(
            self.getHeight(newRoot.leftNode),
            self.getHeight(newRoot.rightNode)
        )

        # Return the new top node
        return newRoot

    def leftRotate(self, doomedNode):  # It creates a function to fix a tree leaning too far right

        '''
        LEFT ROTATION

            (10)
               🡦
               (20)
                  🡦
                  (30)

        becomes:

               (20)
              🡧   🡦
           (10)  (30)
        '''

        # Grab doomedNode's right child
        newRoot = doomedNode.rightNode  # It picks the right child to become the new top

        # Store subtree that gets moved
        movedSubtree = newRoot.leftNode  # It saves part of the tree that would otherwise be lost

        # Rotation happens here
        newRoot.leftNode = doomedNode  # It moves the old root down to the left
        doomedNode.rightNode = movedSubtree  # It reconnects the saved subtree safely

        # Update heights
        doomedNode.height = 1 + max(
            self.getHeight(doomedNode.leftNode),
            self.getHeight(doomedNode.rightNode)
        )

        newRoot.height = 1 + max(
            self.getHeight(newRoot.leftNode),
            self.getHeight(newRoot.rightNode)
        )

        return newRoot

    # ==========================================================
    # INSERT
    # ==========================================================

    def insert(self, data):  # It creates a public function to add a new number to the tree

        print(f"Inserting {data}")

        self.root = self._insert(self.root, data)  # It starts recursive insertion from the top of the tree

        self.numberOfNodes += 1

    def _insert(self, currentNode, data):  # It creates the recursive helper that actually places the node

        '''
        Recursive insertion means:

        The function keeps calling itself deeper and deeper
        down the tree until it finds an empty space.
        '''

        # Found empty spot
        if currentNode is None:

            '''
            Example:

                 (9)
                🡧

               None

            becomes:

                 (9)
                🡧
               (4)
            '''

            return Node(data)

        # LEFT SIDE
        if data < currentNode.data:

            '''
            Smaller numbers travel left 🡧
            '''

            currentNode.leftNode = self._insert(  # It keeps searching down the left side
                currentNode.leftNode,
                data
            )

        # RIGHT SIDE
        elif data > currentNode.data:

            '''
            Bigger numbers travel right 🡦
            '''

            currentNode.rightNode = self._insert(  # It keeps searching down the right side
                currentNode.rightNode,
                data
            )

        else:
            # Duplicate numbers are ignored
            return currentNode

        # ======================================================
        # UPDATE HEIGHT
        # ======================================================

        currentNode.height = 1 + max(
            self.getHeight(currentNode.leftNode),
            self.getHeight(currentNode.rightNode)
        )

        # ======================================================
        # CHECK BALANCE
        # ======================================================

        balance = self.getBalance(currentNode)  # It checks if the tree is still balanced

        '''
        GOOD balances:
            -1
             0
             1

        BAD balances:
            -2
             2

        If balance becomes too large,
        the tree is leaning too much.
        '''

        # ======================================================
        # LEFT LEFT CASE
        # ======================================================

        '''
                (30)
               🡧
             (20)
            🡧
          (10)

        Too heavy on LEFT-LEFT side
        '''

        if balance > 1 and data < currentNode.leftNode.data:  # It detects a left-heavy problem that needs fixing
            return self.rightRotate(currentNode)  # It fixes the imbalance by rotating right

        # ======================================================
        # RIGHT RIGHT CASE
        # ======================================================

        '''
          (10)
              🡦
              (20)
                   🡦
                   (30)

        Too heavy on RIGHT-RIGHT side
        '''

        if balance < -1 and data > currentNode.rightNode.data:  # It detects a right-heavy problem
            return self.leftRotate(currentNode)  # It fixes it by rotating left

        # ======================================================
        # LEFT RIGHT CASE
        # ======================================================

        '''
                (30)
               🡧
             (10)
                 🡦
                 (20)

        Fix:
        1. Left rotate child
        2. Right rotate parent
        '''

        if balance > 1 and data > currentNode.leftNode.data:  # It detects a tricky left-right case

            currentNode.leftNode = self.leftRotate(  # It fixes the child first
                currentNode.leftNode
            )

            return self.rightRotate(currentNode)  # It finishes fixing the imbalance

        # ======================================================
        # RIGHT LEFT CASE
        # ======================================================

        '''
            (10)
                🡦
                (30)
               🡧
             (20)

        Fix:
        1. Right rotate child
        2. Left rotate parent
        '''

        if balance < -1 and data < currentNode.rightNode.data:  # It detects a right-left case

            currentNode.rightNode = self.rightRotate(  # It fixes the child first
                currentNode.rightNode
            )

            return self.leftRotate(currentNode)  # It completes the fix.

        return currentNode

    # ==========================================================
    # SEARCH
    # ==========================================================

    def search(self, target):

        print(f"Searching for {target}: ", end='')

        currentNode = self.root  # It starts searching from the top

        while currentNode is not None:  # It keeps searching until we run out of nodes

            # TARGET FOUND
            if currentNode.data == target:
                return "Found"

            # Smaller numbers go left
            elif target < currentNode.data:
                currentNode = currentNode.leftNode

            # Bigger numbers go right
            else:
                currentNode = currentNode.rightNode

        return "Not Found"

    # ==========================================================
    # SIMPLE TREE DISPLAY
    # ==========================================================

    def printTree(self, node=None, level=0, prefix="ROOT: "):

        '''
        This prints the tree sideways.

        Example:

                20
              /   \
            10     30

        might print as:

        ROOT: 20
            L--- 10
            R--- 30
        '''

        if node is None:  # It starts from the root if no node is given
            node = self.root

        if node is not None:

            print(" " * (level * 4) +
                  prefix +
                  str(node.data) +
                  f" (h={node.height})")  # It prints the node with spacing and its height

            if node.leftNode is not None:  # It checks if there is a left child
                self.printTree(
                    node.leftNode,
                    level + 1,
                    "L--- "
                )  # It prints the left subtree

            if node.rightNode is not None:  # It checks if there is a right child
                self.printTree(
                    node.rightNode,
                    level + 1,
                    "R--- "
                )  # It prints the right subtree


# ==============================================================
# TESTING
# ==============================================================

avl = AVLTree()

avl.insert(9)
avl.insert(4)
avl.insert(6)
avl.insert(20)
avl.insert(170)
avl.insert(15)
avl.insert(1)

print()
print("TREE:")
avl.printTree()

print()
print(avl.search(170))
print(avl.search(4))
print(avl.search(999))