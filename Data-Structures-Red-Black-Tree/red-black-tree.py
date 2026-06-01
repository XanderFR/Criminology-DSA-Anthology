class Node:
    '''
    Every circle in the Red-Black Tree is a Node.

              (data)
             🡧     🡦
          left     right

    Red-Black Trees are SPECIAL Binary Search Trees.

    They automatically keep themselves balanced
    using COLORS instead of heights.

    Every node is either:
        🔴 RED
        ⚫ BLACK

    The colors follow special rules that prevent
    the tree from becoming too stretched.

    -------------------------------------------------
    RED-BLACK TREE RULES
    -------------------------------------------------

    RULE 1:
    Every node is either RED or BLACK.

    RULE 2:
    The ROOT must always be BLACK.

    RULE 3:
    RED nodes cannot touch RED nodes.

           🔴
          🡧
        🔴   ❌ BAD

    RULE 4:
    Every path to empty space must contain
    the same number of BLACK nodes.

    These rules keep the tree balanced.
    '''

    def __init__(self, data):

        self.data = data

        # Left arrow 🡧
        self.leftNode = None

        # Right arrow 🡦
        self.rightNode = None

        # Parent pointer
        #
        # AVL trees usually do not need this,
        # but Red-Black trees use parents a LOT
        # while fixing colors and rotations.
        self.parentNode = None

        # New nodes ALWAYS start RED
        #
        # Why?
        #
        # Adding a RED node causes fewer rule problems.
        # Because adding RED usually breaks fewer rules
        # It’s easier to fix later
        self.color = "RED"


class RedBlackTree:

    def __init__(self):

        # ROOT is the top of the tree
        self.root = None

        self.numberOfNodes = 0

    # ==========================================================
    # HELPER FUNCTION
    # ==========================================================

    def getColor(self, node):

        '''
        Empty space counts as BLACK.

        This is VERY important in Red-Black Trees.

        Example:

              (10 BLACK)
               🡧
              None

        That None is treated like a BLACK node.
        '''

        if node is None:
            return "BLACK"

        return node.color

    # ==========================================================
    # LEFT ROTATION
    # ==========================================================

    def leftRotate(self, doomedNode):  # Because sometimes the tree leans too far RIGHT.
        # A left rotation spins the tree to balance it

        '''
        LEFT ROTATION

            BEFORE

               (10)
                   🡦
                   (20)
                        🡦
                        (30)

            AFTER

                    (20)
                   🡧   🡦
                (10)  (30)

        Think of rotations like little tree spins.
        '''

        # Grab the right child
        newRoot = doomedNode.rightNode  # Because the right child is about to move upward and become the new top

        # Store subtree that gets moved
        movedSubtree = newRoot.leftNode  # Because during rotation, one little subtree gets displaced.
        # We temporarily save it so it doesn’t disappear

        # Rotation happens here
        newRoot.leftNode = doomedNode  # Because the old top node moves down to the LEFT side.
        # This is the actual rotation

        doomedNode.rightNode = movedSubtree  # Because the moved subtree must reconnect somewhere.
        # Otherwise we'd lose part of the tree

        # Fix parent connection for moved subtree
        if movedSubtree is not None:  # Because we only fix parent links if a subtree actually exists
            movedSubtree.parentNode = doomedNode  # Because the moved subtree now belongs under the old node

        # newRoot takes doomedNode's old parent
        newRoot.parentNode = doomedNode.parentNode  # Because the new root takes the old root’s old position in the tree

        # If doomedNode WAS the root...
        if doomedNode.parentNode is None:  # Because we must check if we are rotating the actual ROOT.
            # The root has no parent

            self.root = newRoot  # Because after rotation, the new node becomes the root of the whole tree

        else:

            # Was doomedNode a LEFT child?
            if doomedNode == doomedNode.parentNode.leftNode:  # Because we need to know whether the old node was a
                # LEFT child

                doomedNode.parentNode.leftNode = newRoot  # Because the parent must now point to the new rotated node

            # Otherwise it was a RIGHT child
            else:

                doomedNode.parentNode.rightNode = newRoot  # Because if it wasn’t a LEFT child, it must have been a
                # RIGHT child

        # Finish rotation
        doomedNode.parentNode = newRoot  # Because after rotation, the old node is now underneath the new root.
        # So its parent changes

    # ==========================================================
    # RIGHT ROTATION
    # ==========================================================

    def rightRotate(self, doomedNode):  # Because sometimes the tree leans too far LEFT.
        # Right rotation balances it

        '''
        RIGHT ROTATION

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

        # Grab left child
        newRoot = doomedNode.leftNode  # Because the left child is about to move upward

        # Store subtree that gets moved
        movedSubtree = newRoot.rightNode  # Because a small subtree gets displaced during rotation.
        # We save it temporarily

        # Rotation
        newRoot.rightNode = doomedNode  # Because the old top moves down to the RIGHT

        doomedNode.leftNode = movedSubtree  # Because the moved subtree must reconnect properly

        # Fix parent connection
        if movedSubtree is not None:  # Because we only fix parents if the subtree exists.
            movedSubtree.parentNode = doomedNode  # Because the subtree now lives under the old node.

        # Connect newRoot upward
        newRoot.parentNode = doomedNode.parentNode  # Because the new root takes the old root’s old place

        # If rotating the ROOT
        if doomedNode.parentNode is None:  # Because maybe we rotated the whole tree root

            self.root = newRoot  # Because the new node becomes the top of the whole tree

        else:

            # Was doomedNode LEFT child?
            if doomedNode == doomedNode.parentNode.leftNode:  # Because we need to know which side to reconnect

                doomedNode.parentNode.leftNode = newRoot  # Because the parent’s LEFT pointer must update

            else:

                doomedNode.parentNode.rightNode = newRoot  # Because otherwise the RIGHT pointer updates

        doomedNode.parentNode = newRoot  # Because the old node now lives under the new root

    # ==========================================================
    # INSERT
    # ==========================================================

    def insert(self, data):

        print(f"Inserting {data}")

        # Create new RED node
        newNode = Node(data)  # Because we create the new node object before placing it into the tree

        # ======================================================
        # NORMAL BST INSERTION FIRST
        # ======================================================

        parentNode = None  # Because we don’t yet know who the parent will be

        currentNode = self.root  # Because searching always starts from the root

        '''
        We first insert EXACTLY like a BST.

        Smaller -> LEFT
        Bigger  -> RIGHT
        '''

        while currentNode is not None:  # Because we keep walking through the tree until we hit empty space

            parentNode = currentNode  # Because before moving downward, we remember where we came from

            # Go LEFT
            if newNode.data < currentNode.data:

                currentNode = currentNode.leftNode  # Because we move LEFT to continue searching

            # Go RIGHT
            elif newNode.data > currentNode.data:

                currentNode = currentNode.rightNode  # Because we move RIGHT to continue searching

            else:

                '''
                Duplicate values are ignored.
                '''

                return

        # Connect parent
        newNode.parentNode = parentNode  # Because the new node must remember its parent

        # Empty tree case
        if parentNode is None:  # Because if there is no parent, the tree was empty

            self.root = newNode  # Because the first inserted node becomes the root

        # Connect LEFT
        elif newNode.data < parentNode.data:

            parentNode.leftNode = newNode

        # Connect RIGHT
        else:

            parentNode.rightNode = newNode

        self.numberOfNodes += 1

        # ======================================================
        # FIX RED-BLACK RULES
        # ======================================================

        self.fixInsert(newNode)  # Because inserting RED nodes can break Red-Black rules. This repairs the tree

    # ==========================================================
    # FIX INSERT
    # ==========================================================

    def fixInsert(self, currentNode):  # Because this function fixes broken Red-Black rules after insertion

        '''
        This is the magical balancing section.

        The node was inserted RED.

        Sometimes this breaks Red-Black rules.

        We now repair the tree using:
            - recoloring
            - rotations
        '''

        # Keep fixing while:
        #
        # 1. currentNode is NOT root
        # 2. parent is RED
        #
        # Why?
        #
        # RED parent + RED child is ILLEGAL.
        while (currentNode != self.root and
               self.getColor(currentNode.parentNode) == "RED"):
        # Because Red-Black Trees cannot have: RED parent + RED child So we keep fixing while that bad situation exists

            '''
            GRANDPARENT exists because
            parent is RED and root is always BLACK.
            '''

            grandparent = currentNode.parentNode.parentNode  # Because fixing often involves: current node, parent,
        # grandparent
        # All three matter. The grandparent helps decide rotations and recoloring

            # ==================================================
            # PARENT IS LEFT CHILD
            # ==================================================

            if currentNode.parentNode == grandparent.leftNode:  # Because the fixing rules depend on whether the parent
                # is LEFT or RIGHT

                '''
                UNCLE = opposite-side sibling of parent
                '''

                uncle = grandparent.rightNode  # Because we also need to examine the "uncle" node
                # Because if parent is LEFT child, then the uncle is on the RIGHT side
                # The uncle’s color helps decide what repair to do

                # ==============================================
                # CASE 1:
                # UNCLE IS RED
                # ==============================================

                if self.getColor(uncle) == "RED":  # Because if the uncle is RED, we can often fix things just by
                    # recoloring
                    # Because if BOTH parent and uncle are RED:
                    #
                    #       BLACK grandparent
                    #        /           \
                    #     RED parent   RED uncle
                    #
                    # then we can fix things using COLORS only.
                    #
                    # No rotations needed yet.

                    '''
                    BEFORE

                          ⚫ grandparent
                         🡧           🡦
                      🔴 parent     🔴 uncle
                     🡧
                  🔴 current

                    Two RED children under BLACK parent.

                    We recolor instead of rotating.
                    '''

                    currentNode.parentNode.color = "BLACK"  # Because the RED parent must stop being RED
                    # Turning it BLACK removes the illegal RED-RED problem

                    uncle.color = "BLACK"  # Because the RED uncle also changes to BLACK
                    # Because the uncle also becomes BLACK.
                    # This keeps both sides balanced

                    grandparent.color = "RED"  # Because the grandparent absorbs the "redness"
                    # Because we "push the redness upward."
                    # It’s like moving the problem higher

                    '''
                    Problem may move upward now,
                    so continue checking higher.
                    '''

                    currentNode = grandparent  # Because the problem may have moved upward.
                    # Because the problem may now exist higher in the tree
                    # So we continue checking higher

                else:  # Uncle is BLACK
                    # If uncle is BLACK, recoloring alone is not enough.
                    # Now we may need rotations.

                    # ==========================================
                    # CASE 2:
                    # LEFT-RIGHT SHAPE
                    # ==========================================

                    if currentNode == currentNode.parentNode.rightNode:  # Because this checks for a zig-zag shape
                        # This shape is awkward.
                        # We first transform it into a straight line

                        '''
                              grandparent
                              🡧
                           parent
                               🡦
                              current

                        First:
                        rotate LEFT around parent
                        '''

                        currentNode = currentNode.parentNode  # Because we rotate around the parent next
                        # We move our focus upward

                        self.leftRotate(currentNode)  # Because the zig-zag shape must first become a straight line
                        # Because a LEFT rotation straightens the zig-zag shape.
                        # It turns: left-right
                        # into: left-left
                        # which is easier to fix

                    # ==========================================
                    # CASE 3:
                    # LEFT-LEFT SHAPE
                    # ==========================================

                    '''
                            grandparent
                            🡧
                         parent
                         🡧
                      current

                    Rotate RIGHT around grandparent.
                    '''

                    currentNode.parentNode.color = "BLACK"  # Because after rotation, the parent becomes safe as BLACK
                    # That fixes the RED-RED problem.

                    grandparent.color = "RED"  # Because the grandparent changes to RED before rotation
                    # Because the grandparent moves downward after rotation.
                    # So it becomes RED.

                    self.rightRotate(grandparent)  # Because the tree needs balancing
                    # Because the LEFT-LEFT shape is too heavy on the left side.
                    #
                    # A RIGHT rotation balances it.
                    #
                    # Before:
                    #
                    #       grandparent
                    #        /
                    #     parent
                    #     /
                    #  current
                    #
                    # After:
                    #
                    #       parent
                    #       /   \
                    #  current grandparent
                    #
                    # Balanced again

            # ==================================================
            # PARENT IS RIGHT CHILD
            # ==================================================

            else:

                '''
                Mirror image of above logic.
                '''

                uncle = grandparent.leftNode  # Because this is the mirrored RIGHT-side version
                # Because now the parent is on the RIGHT side.
                # So the uncle is on the LEFT

                # ==============================================
                # CASE 1:
                # UNCLE IS RED
                # ==============================================

                if self.getColor(uncle) == "RED":  # Because the same recoloring trick works here too

                    currentNode.parentNode.color = "BLACK"  # Because the RED parent must stop being RED

                    uncle.color = "BLACK"  # Because both children become BLACK

                    grandparent.color = "RED"  # Because redness gets pushed upward again

                    currentNode = grandparent  # Because we continue checking higher up

                else:

                    # ==========================================
                    # CASE 2:
                    # RIGHT-LEFT SHAPE
                    # ==========================================

                    if currentNode == currentNode.parentNode.leftNode:  # Because this detects the opposite zig-zag
                        # shape
                        # Because this checks for another zig-zag:
                        #
                        # grandparent
                        #      \
                        #     parent
                        #     /
                        #  current

                        currentNode = currentNode.parentNode  # Because we prepare to rotate around the parent

                        self.rightRotate(currentNode)  # Because we straighten the zig-zag
                        # Because the RIGHT rotation straightens the zig-zag into a straight line

                    # ==========================================
                    # CASE 3:
                    # RIGHT-RIGHT SHAPE
                    # ==========================================

                    currentNode.parentNode.color = "BLACK"  # Because the parent becomes the safe BLACK node

                    grandparent.color = "RED"  # Because the grandparent moves downward after rotation

                    self.leftRotate(grandparent)  # Because this final rotation balances the tree
                    # Because the tree is too heavy on the RIGHT side.
                    # A LEFT rotation balances it

        # ROOT MUST ALWAYS BE BLACK
        self.root.color = "BLACK"  # Because Red-Black Trees REQUIRE the root to always be BLACK. Always.
        # Even if earlier repairs changed colors, we force the root back to BLACK at the end

    # ==========================================================
    # SEARCH
    # ==========================================================

    def search(self, target):

        print(f"Searching for {target}: ", end='')

        currentNode = self.root

        '''
        Search is EXACTLY like BST and AVL search.
        '''

        while currentNode is not None:

            # FOUND
            if currentNode.data == target:
                return "Found"

            # Move LEFT
            elif target < currentNode.data:

                currentNode = currentNode.leftNode

            # Move RIGHT
            else:

                currentNode = currentNode.rightNode

        return "Not Found"

    # ==========================================================
    # PRINT TREE
    # ==========================================================

    def printTree(self, node=None, level=0, prefix="ROOT: "):

        '''
        Prints the tree sideways.

        Example:

        ROOT: 20 (BLACK)
            L--- 10 (RED)
            R--- 30 (RED)
        '''

        if node is None:
            node = self.root

        if node is not None:

            print(
                " " * (level * 4) +
                prefix +
                str(node.data) +
                f" ({node.color})"
            )

            if node.leftNode is not None:

                self.printTree(
                    node.leftNode,
                    level + 1,
                    "L--- "
                )

            if node.rightNode is not None:

                self.printTree(
                    node.rightNode,
                    level + 1,
                    "R--- "
                )


# ==============================================================
# TESTING
# ==============================================================

rb = RedBlackTree()

rb.insert(9)
rb.insert(4)
rb.insert(6)
rb.insert(20)
rb.insert(170)
rb.insert(15)
rb.insert(1)

print()
print("TREE:")
rb.printTree()

print()
print(rb.search(170))
print(rb.search(4))
print(rb.search(999))