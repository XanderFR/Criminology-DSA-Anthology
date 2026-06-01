# ABOUT: A digital forensics dashboard that uses a self-balancing Red-Black Tree to efficiently store, search, and
# visualize cybercrime evidence with real-time insertion, traversal, and structural balancing.
# Built with: Python, Streamlit

# =========================================================
# DIGITAL FORENSICS REGISTRY SYSTEM
# =========================================================
#
# This project demonstrates a RED-BLACK TREE
# inside a cybercrime / digital forensics system.
#
# =========================================================
# WHAT IS DIGITAL FORENSICS?
# =========================================================
#
# Digital forensics means:
#
# investigating digital evidence.
#
# Example evidence:
# - phones
# - laptops
# - USB drives
# - hacked files
# - malware samples
#
# Police cybercrime units often collect:
# - timestamps
# - evidence IDs
# - seized devices
# - crime categories
#
# =========================================================
# WHAT IS A RED-BLACK TREE?
# =========================================================
#
# A Red-Black Tree is a SPECIAL Binary Search Tree.
#
# It automatically keeps itself balanced using:
#
# 🔴 RED nodes
# ⚫ BLACK nodes
#
# =========================================================
# WHY DOES BALANCE MATTER?
# =========================================================
#
# BAD TREE:
#
# 10
#   \
#    20
#      \
#       30
#
# This becomes slow.
#
# GOOD RED-BLACK TREE:
#
#       20
#      /  \
#    10   30
#
# Red-Black Trees automatically rebalance
# themselves using:
#
# - recoloring
# - rotations
#
# This keeps searching fast.
#
# =========================================================

# STREAMLIT
#
# Streamlit turns Python into a website.
import streamlit as st

# RANDOM
#
# Used for simulation mode.
import random

# =========================================================
# PAGE SETUP
# =========================================================

st.set_page_config(
    page_title="Digital Forensics Registry System"
)

st.title("🧬 Digital Forensics Registry System")

# =========================================================
# HOW TO USE THIS APP
# =========================================================

st.subheader("📘 HOW TO USE THIS APP")

st.markdown("""

Welcome to the **Digital Forensics Registry System**.

This app demonstrates how a RED-BLACK TREE
can organize digital evidence efficiently.

---

# 🌳 WHAT DOES THE RED-BLACK TREE DO?

The tree stores evidence records.

Smaller timestamps go LEFT.

Bigger timestamps go RIGHT.

The Red-Black Tree automatically:
- recolors nodes
- performs rotations
- stays balanced

This keeps searching fast.

---

# ➕ 1. ADD EVIDENCE

Enter:
- evidence ID
- crime type
- timestamp
- device name

Then click:

✅ Insert Evidence

The Red-Black Tree will:
- place the evidence correctly
- check Red-Black rules
- rebalance itself if necessary

---

# 🔍 2. SEARCH EVIDENCE

Enter a timestamp.

The tree will:
- move LEFT for smaller timestamps
- move RIGHT for larger timestamps

You will also see:
- traversal path
- whether the evidence exists

---

# 🎲 3. SIMULATION MODE

This simulates cybercrime investigators
collecting random new evidence.

The system randomly creates:
- malware evidence
- seized devices
- ransomware files
- phishing evidence

---

# 🌳 4. TREE VISUALIZATION

This section shows:
- ROOT node
- LEFT branches
- RIGHT branches
- node colors

Example:

ROOT: 50 (BLACK)

L--- 20 (RED)

R--- 80 (RED)

---

# 📊 5. FORENSICS DASHBOARD

This displays:
- total evidence
- root node color
- number of rotations
- newest evidence

---

# 🔥 6. MOST RECENT EVIDENCE

The newest timestamp is found by traveling:

RIGHT -> RIGHT -> RIGHT

The furthest RIGHT node contains
the newest evidence.

---

# 📋 7. SORTED EVIDENCE DATABASE

The tree performs:

LEFT -> ROOT -> RIGHT traversal

This displays all evidence
from oldest to newest.

""")

st.divider()

# =========================================================
# NODE CLASS
# =========================================================
#
# Every circle inside the Red-Black Tree
# is called a NODE.
#
# Example:
#
#            (50)
#           🡧    🡦
#
# Each node stores:
# - evidence ID
# - crime type
# - device
# - timestamp
# - color
# - left arrow
# - right arrow
# - parent arrow
#
# =========================================================


class Node:

    def __init__(
        self,
        evidenceID,
        crimeType,
        deviceName,
        timestamp
    ):

        # Evidence ID
        self.evidenceID = evidenceID

        # Crime category
        self.crimeType = crimeType

        # Device seized
        self.deviceName = deviceName

        # Timestamp
        #
        # IMPORTANT:
        #
        # The Red-Black Tree organizes
        # nodes using timestamp values.
        #
        self.timestamp = timestamp

        # LEFT arrow
        self.leftNode = None

        # RIGHT arrow
        self.rightNode = None

        # PARENT arrow
        self.parentNode = None

        # =================================================
        # NODE COLOR
        # =================================================
        #
        # New nodes ALWAYS start RED.
        #
        # Why?
        #
        # Starting RED causes fewer
        # balancing problems.
        #
        # =================================================

        self.color = "RED"


# =========================================================
# RED-BLACK TREE CLASS
# =========================================================


class RedBlackTree:

    def __init__(self):

        # ROOT is the top node
        self.root = None

        # Count rotations
        self.rotationCount = 0

        # Count recolors
        self.recolorCount = 0

    # =====================================================
    # GET COLOR
    # =====================================================

    def getColor(self, node):

        # Empty space counts as BLACK
        if node is None:
            return "BLACK"

        return node.color

    # =====================================================
    # LEFT ROTATION
    # =====================================================

    def leftRotate(self, doomedNode):
        # Because we are defining a rule for fixing a “tilted” part of the tree.
        #
        # A left rotation means:
        # 👉 “Push this node down and pull its right child up.”
        #
        # doomedNode is the node that is currently “out of balance.”

        self.rotationCount += 1

        # Grab right child
        newRoot = doomedNode.rightNode
        # Because the right child is going to become the new top of this small subtree.
        #
        # We are saying:
        # 👉 “The right kid becomes the boss.”

        # Store moving subtree
        movedSubtree = newRoot.leftNode
        # Because we don’t want to lose part of the tree during the rotation.
        #
        # This stores a “middle piece” that must be moved safely.
        #
        # Think:
        # 👉 “Hold this branch so it doesn’t disappear.”

        # Rotation happens
        newRoot.leftNode = doomedNode
        # Because we are flipping the structure.
        #
        # The old parent becomes the left child of the new root.
        #
        # 👉 “The boss goes down to the left side.”

        doomedNode.rightNode = movedSubtree
        # Because we reconnect the saved subtree so nothing is lost.
        #
        # We are saying:
        # 👉 “Put the saved piece back where it belongs.”

        # Fix parent pointer
        if movedSubtree is not None: # Because sometimes there is no subtree to move.
            # We only fix parent links if something actually exists

            movedSubtree.parentNode = doomedNode
            # Because we must update “who is my parent?”
            #
            # Without this, the tree would get confused and broken

        # Connect upward
        newRoot.parentNode = doomedNode.parentNode
        # Because the new root must connect to the rest of the tree above it.
        #
        # We are saying:
        # 👉 “You now report to the same boss your old boss had.”

        # ROOT case
        if doomedNode.parentNode is None:
            # Because this checks if we are rotating the very top of the tree.
            #
            # If yes → special case

            self.root = newRoot
            # Because if the old node was the root, the new root must replace it.
            #
            # 👉 “The tree gets a new king.”

        else: # Because if we are NOT at the root, we must reconnect to a parent node

            # LEFT child case
            if doomedNode == doomedNode.parentNode.leftNode:
                # Because we need to know:
                # 👉 “Was this node a left child or right child?”
                #
                # This decides where to reconnect

                doomedNode.parentNode.leftNode = newRoot
                # Because we replace the old child with the new root on the left side

            # RIGHT child case
            else:  # Because if it wasn’t on the left, it must have been on the right

                doomedNode.parentNode.rightNode = newRoot
                # Because we reconnect the rotated structure on the right side

        doomedNode.parentNode = newRoot
        # Because now the old node has a new parent after rotation.
        #
        # 👉 “The old boss now reports to the new boss.”

    # =====================================================
    # RIGHT ROTATION
    # =====================================================

    def rightRotate(self, doomedNode):
        # Because we need the opposite fix:
        # 👉 “Pull the left child up instead.”

        self.rotationCount += 1

        # Grab left child
        newRoot = doomedNode.leftNode
        # Because the left child becomes the new root of this subtree

        # Store moving subtree
        movedSubtree = newRoot.rightNode
        # Because we must temporarily store the part that might get moved

        # Rotation happens
        newRoot.rightNode = doomedNode
        # Because we flip the structure in the opposite direction

        doomedNode.leftNode = movedSubtree # Because we restore the saved piece back into the tree

        # Fix parent pointer
        if movedSubtree is not None:
            # Because we must keep parent links correct so nothing gets “lost in the family tree.”

            movedSubtree.parentNode = doomedNode

        # Connect upward
        newRoot.parentNode = doomedNode.parentNode  # Because the new root must connect to the upper part of the tree

        # ROOT case
        if doomedNode.parentNode is None:  # Because if we rotated the top node, the tree needs a new root

            self.root = newRoot

        else:

            if doomedNode == doomedNode.parentNode.leftNode:
                # Because we must figure out where the old node used to sit.

                doomedNode.parentNode.leftNode = newRoot
                # Because we replace the old child connection with the new structure

            else:
                # Because otherwise we reconnect it on the right side
                doomedNode.parentNode.rightNode = newRoot

        doomedNode.parentNode = newRoot  # Because after rotation, relationships change and must be updated

    # =====================================================
    # INSERT
    # =====================================================

    def insert(
        self,
        evidenceID,
        crimeType,
        deviceName,
        timestamp
    ):

        # Create new RED node
        newNode = Node(
            evidenceID,
            crimeType,
            deviceName,
            timestamp
        )

        parentNode = None

        currentNode = self.root

        # =================================================
        # NORMAL BST INSERTION
        # =================================================

        while currentNode is not None:

            parentNode = currentNode

            # LEFT SIDE
            if timestamp < currentNode.timestamp:

                currentNode = currentNode.leftNode

            # RIGHT SIDE
            elif timestamp > currentNode.timestamp:

                currentNode = currentNode.rightNode

            # DUPLICATES IGNORED
            else:
                return

        # Connect parent
        newNode.parentNode = parentNode

        # Empty tree
        if parentNode is None:

            self.root = newNode

        # LEFT insert
        elif timestamp < parentNode.timestamp:

            parentNode.leftNode = newNode

        # RIGHT insert
        else:

            parentNode.rightNode = newNode

        # Fix Red-Black rules
        self.fixInsert(newNode)

    # =====================================================
    # FIX INSERT
    # =====================================================

    def fixInsert(self, currentNode):
        # Because we are fixing the tree after inserting a new node so it follows Red-Black Tree rules

        while (
                currentNode != self.root and
                self.getColor(currentNode.parentNode) == "RED"
        ):
            # Because we keep fixing as long as we are not at the root and the parent is red (which is not allowed)

            grandparent = (
                currentNode.parentNode.parentNode
            )
            # Because we need to look one level higher to understand the structure and decide how to fix it

            # =================================================
            # PARENT IS LEFT CHILD
            # =================================================

            if (
                    currentNode.parentNode
                    == grandparent.leftNode
            ):
                # Because we are handling the case where the parent is on the left side of the grandparent

                uncle = grandparent.rightNode
                # Because the uncle is the grandparent's right child and helps decide whether we recolor or rotate

                # RED UNCLE CASE
                if self.getColor(uncle) == "RED":
                    # Because if the uncle is red, we fix the problem by recoloring instead of rotating

                    currentNode.parentNode.color = "BLACK"
                    # Because we make the parent black to remove the red-red conflict

                    uncle.color = "BLACK"
                    # Because we also make the uncle black to stabilize that side of the tree

                    grandparent.color = "RED"
                    # Because we push the problem upward by turning the grandparent red

                    self.recolorCount += 3
                    # Because we changed the color of three nodes and want to track that

                    currentNode = grandparent
                    # Because we move up the tree to keep fixing higher-level problems if needed

                else:
                    # Because the uncle is black or missing, so we must fix using rotations instead of recoloring

                    # LEFT-RIGHT CASE
                    if (
                            currentNode ==
                            currentNode.parentNode.rightNode
                    ):
                        # Because this is a zig-zag shape that needs to be straightened first

                        currentNode = (
                            currentNode.parentNode
                        )
                        # Because we move up one level to prepare for rotation

                        self.leftRotate(currentNode)
                        # Because we rotate left to straighten the tree before final fixing

                    # LEFT-LEFT CASE
                    currentNode.parentNode.color = "BLACK"
                    # Because we make the parent black to satisfy Red-Black Tree rules

                    grandparent.color = "RED"
                    # Because we push red color down to rebalance the structure

                    self.rightRotate(grandparent)
                    # Because we rotate right to fix the imbalance and restore order

            # =================================================
            # PARENT IS RIGHT CHILD
            # =================================================

            else:
                # Because this is the mirror case where the parent is on the right side of the grandparent

                uncle = grandparent.leftNode
                # Because now the uncle is the grandparent's left child

                # RED UNCLE CASE
                if self.getColor(uncle) == "RED":
                    # Because red uncle means we fix the problem using recoloring

                    currentNode.parentNode.color = "BLACK"
                    # Because we remove the red-red conflict by making parent black

                    uncle.color = "BLACK"
                    # Because we also make the uncle black to balance both sides

                    grandparent.color = "RED"
                    # Because we push the problem upward again

                    self.recolorCount += 3
                    # Because three nodes had their colors changed

                    currentNode = grandparent
                    # Because we continue fixing higher in the tree

                else:
                    # Because the uncle is black or missing, so we must rotate instead of recolor

                    # RIGHT-LEFT CASE
                    if (
                            currentNode ==
                            currentNode.parentNode.leftNode
                    ):
                        # Because this is a zig-zag shape that must be straightened first

                        currentNode = (
                            currentNode.parentNode
                        )
                        # Because we move up one level before rotation

                        self.rightRotate(currentNode)
                        # Because we rotate right to straighten the structure

                    # RIGHT-RIGHT CASE
                    currentNode.parentNode.color = "BLACK"
                    # Because we fix rule violation by making parent black

                    grandparent.color = "RED"
                    # Because we push red color down to rebalance

                    self.leftRotate(grandparent)
                    # Because we rotate left to restore correct tree structure

        # ROOT MUST ALWAYS BE BLACK
        self.root.color = "BLACK"
        # Because the Red-Black Tree rule says the root can never be red, so we enforce it here

    # =====================================================
    # SEARCH
    # =====================================================

    def search(self, timestamp):

        currentNode = self.root

        path = []

        while currentNode is not None:

            path.append(currentNode.timestamp)

            # FOUND
            if timestamp == currentNode.timestamp:

                return {
                    "found": True,
                    "evidence": currentNode,
                    "path": path
                }

            # LEFT
            elif timestamp < currentNode.timestamp:

                currentNode = currentNode.leftNode

            # RIGHT
            else:

                currentNode = currentNode.rightNode

        return {
            "found": False,
            "evidence": None,
            "path": path
        }

    # =====================================================
    # INORDER TRAVERSAL
    # =====================================================

    def inorder(self, node, result):

        if node is None:
            return

        self.inorder(node.leftNode, result)

        result.append(node)

        self.inorder(node.rightNode, result)

    # =====================================================
    # TREE VISUALIZER
    # =====================================================

    def buildTreeText(
        self,
        node,
        level=0,
        text="ROOT: "
    ):

        if node is None:
            return ""

        result = (
            " " * (level * 4)
            + text
            + f"{node.timestamp}"
            + f" ({node.color})"
            + "\n"
        )

        if node.leftNode is not None:

            result += self.buildTreeText(
                node.leftNode,
                level + 1,
                "L--- "
            )

        if node.rightNode is not None:

            result += self.buildTreeText(
                node.rightNode,
                level + 1,
                "R--- "
            )

        return result

    # =====================================================
    # GET NEWEST EVIDENCE
    # =====================================================

    def getNewestEvidence(self):

        if self.root is None:
            return None

        currentNode = self.root

        # Furthest RIGHT = biggest timestamp
        while currentNode.rightNode is not None:

            currentNode = currentNode.rightNode

        return currentNode


# =========================================================
# SESSION STATE
# =========================================================
#
# Streamlit refreshes constantly.
#
# session_state keeps the tree alive.
#
# =========================================================

if "rbTree" not in st.session_state:

    st.session_state.rbTree = RedBlackTree()

rbTree = st.session_state.rbTree

# =========================================================
# LOAD DEMO DATA
# =========================================================

def loadDemoData(rbTree):

    demoEvidence = [
        ("CASE-1001", "Malware", "Laptop", 10),
        ("CASE-1002", "Ransomware", "USB Drive", 25),
        ("CASE-1003", "Phishing", "Mobile Phone", 40),
        ("CASE-1004", "Fraud", "Hard Drive", 15),
        ("CASE-1005", "Identity Theft", "Laptop", 60),
        ("CASE-1006", "Cyberstalking", "Mobile Phone", 70),
        ("CASE-1007", "Malware", "USB Drive", 5),
        ("CASE-1008", "Ransomware", "Hard Drive", 85),
        ("CASE-1009", "Phishing", "Laptop", 55),
        ("CASE-1010", "Fraud", "Mobile Phone", 95),
    ]

    for evidenceID, crimeType, deviceName, timestamp in demoEvidence:

        rbTree.insert(
            evidenceID,
            crimeType,
            deviceName,
            timestamp
        )

# =========================================================
# QUICK TEST DATA
# =========================================================

st.header("🧪 Quick Testing")

if st.button("Load Demo Evidence"):

    if rbTree.root is None:

        loadDemoData(rbTree)

        st.success("Demo evidence loaded into Red-Black Tree.")

    else:

        st.warning(
            "Tree already contains data. Refresh to reload demo set."
        )

# =========================================================
# ADD EVIDENCE
# =========================================================

st.header("➕ Add Evidence")

evidenceID = st.text_input("Evidence ID")

crimeType = st.selectbox(
    "Crime Type",
    [
        "Fraud",
        "Ransomware",
        "Phishing",
        "Malware",
        "Identity Theft",
        "Cyberstalking"
    ]
)

deviceName = st.text_input("Device Name")

timestamp = st.slider(
    "Timestamp",
    1,
    100,
    50
)

if st.button("Insert Evidence"):

    if evidenceID and deviceName:

        rbTree.insert(
            evidenceID,
            crimeType,
            deviceName,
            timestamp
        )

        st.success("Evidence inserted into tree.")

    else:

        st.error("Please complete all fields.")

# =========================================================
# SEARCH SECTION
# =========================================================

st.header("🔍 Search Evidence")

searchTimestamp = st.slider(
    "Search Timestamp",
    1,
    100,
    50,
    key="search"
)

if st.button("Search Red-Black Tree"):

    result = rbTree.search(searchTimestamp)

    if result["found"]:

        evidence = result["evidence"]

        st.success("EVIDENCE FOUND")

        st.write(
            f"Evidence ID: "
            f"{evidence.evidenceID}"
        )

        st.write(
            f"Crime Type: "
            f"{evidence.crimeType}"
        )

        st.write(
            f"Device: "
            f"{evidence.deviceName}"
        )

        st.write(
            f"Timestamp: "
            f"{evidence.timestamp}"
        )

        st.write(
            f"Node Color: "
            f"{evidence.color}"
        )

    else:

        st.error("No evidence found.")

    st.subheader("Traversal Path")

    pathString = " -> ".join(
        map(str, result["path"])
    )

    st.code(pathString)

# =========================================================
# SIMULATION MODE
# =========================================================

st.header("🎲 Simulation Mode")

if st.button("Simulate Random Evidence Seizure"):

    fakeCrimes = [
        "Malware",
        "Ransomware",
        "Fraud",
        "Phishing"
    ]

    fakeDevices = [
        "Laptop",
        "USB Drive",
        "Mobile Phone",
        "Hard Drive"
    ]

    fakeID = (
        "CASE-"
        + str(random.randint(1000, 9999))
    )

    fakeTimestamp = random.randint(1, 100)

    rbTree.insert(
        fakeID,
        random.choice(fakeCrimes),
        random.choice(fakeDevices),
        fakeTimestamp
    )

    st.warning(
        f"New digital evidence seized "
        f"with timestamp {fakeTimestamp}"
    )

# =========================================================
# TREE VISUALIZATION
# =========================================================

st.header("🌳 Red-Black Tree Visualization")

treeText = rbTree.buildTreeText(rbTree.root)

if treeText:

    st.code(treeText)

else:

    st.info("Tree is empty.")

# =========================================================
# FORENSICS DASHBOARD
# =========================================================

st.header("📊 Forensics Dashboard")

allNodes = []

rbTree.inorder(rbTree.root, allNodes)

st.write(f"Total Evidence Items: {len(allNodes)}")

st.write(
    f"Rotations Performed: "
    f"{rbTree.rotationCount}"
)

st.write(
    f"Recolors Performed: "
    f"{rbTree.recolorCount}"
)

if rbTree.root is not None:

    st.write(
        f"Root Color: "
        f"{rbTree.root.color}"
    )

# =========================================================
# NEWEST EVIDENCE
# =========================================================

st.header("🔥 Most Recent Evidence")

newest = rbTree.getNewestEvidence()

if newest is not None:

    st.error(
        f"{newest.evidenceID} | "
        f"{newest.crimeType} | "
        f"Timestamp: {newest.timestamp}"
    )

# =========================================================
# SORTED EVIDENCE DATABASE
# =========================================================

st.header("📋 Sorted Evidence Database")

if allNodes:

    for node in allNodes:

        st.write(
            f"{node.evidenceID} | "
            f"{node.crimeType} | "
            f"{node.deviceName} | "
            f"Timestamp: {node.timestamp} | "
            f"{node.color}"
        )

else:

    st.info("No evidence inserted yet.")

# =========================================================
# RED-BLACK TREE EXPLANATION
# =========================================================

st.header("📘 How Red-Black Trees Work")

st.code("""

RED-BLACK TREE RULES:

1. Every node is RED or BLACK

2. ROOT must always be BLACK

3. RED nodes cannot touch RED nodes

BAD:

🔴
🡧
🔴

4. Every path must contain the same
   number of BLACK nodes

If rules break:
- recoloring happens
- rotations happen

This keeps the tree balanced.

""")

# Run with "cd Data-Structures-Red-Black-Tree/Digital-Forensics-Registry" and then "streamlit run app.py"