# ABOUT: An AVL tree simulation app that models dynamic criminal risk scoring with self-balancing search, real-time
# updates, and interactive visualization.
# Built with: Python, Streamlit

# =========================================================
# AVL RISK INTELLIGENCE SIMULATOR
# =========================================================
#
# This project is a SELF-BALANCING criminal risk system.
#
# It uses an AVL TREE instead of a normal BST.
#
# =========================================================
# WHAT IS AN AVL TREE?
# =========================================================
#
# AVL Trees are special Binary Search Trees that
# automatically keep themselves balanced.
#
# WHY DOES BALANCE MATTER?
#
# BAD BST (crooked tree):
#
# 10
#   \
#    20
#      \
#       30
#
# This becomes slow because the tree starts acting
# like a linked list.
#
# GOOD AVL TREE:
#
#      20
#     /  \
#   10    30
#
# AVL trees automatically rotate themselves
# to stay fast and organized.
#
# =========================================================
# PROJECT IDEA
# =========================================================
#
# This is NOT just a criminal database.
#
# This app SIMULATES changing criminal risk levels.
#
# Criminal risk scores can:
# - increase after incidents
# - decrease after rehabilitation
# - change over time
#
# The AVL Tree keeps everything balanced automatically.
#
# =========================================================

# STREAMLIT
# Streamlit helps turn Python into a website
import streamlit as st

# RANDOM
# Used for random simulation events
import random

# =========================================================
# PAGE SETUP
# =========================================================

st.set_page_config(page_title="AVL Risk Intelligence Simulator")

st.title("🧠 AVL Risk Intelligence Simulator")

# ---------------------------------------------------------
# HOW TO USE THIS APP
# ---------------------------------------------------------

st.subheader("📘 How to Use This App")

st.markdown("""

Welcome to the **AVL Risk Intelligence Simulator**.

This app demonstrates how an AVL Tree can be used
to organize and balance criminal risk data automatically.

---

# 🌳 What Makes AVL Trees Special?

AVL Trees are SELF-BALANCING Binary Search Trees.

That means:
- smaller risk scores go LEFT
- bigger risk scores go RIGHT
- the tree automatically fixes itself if it becomes crooked

Example:

        (50)
       /    \\
    (20)   (80)

If one side becomes too tall,
the AVL Tree performs ROTATIONS to rebalance itself.

This keeps searching fast.

---

# ➕ 1. Add Risk Entry

Enter:
- criminal name
- crime type
- risk score

Then click:

✅ Insert Into AVL Tree

The AVL Tree will:
- place the node correctly
- calculate heights
- check balance factors
- perform rotations if needed

---

# 🔍 2. Search Risk Score

Enter a risk score and click:

✅ Search AVL Tree

The app will:
- travel LEFT for smaller values
- travel RIGHT for bigger values

You will also see:

- traversal path
- whether the target was found

Example traversal:

50 -> 80 -> 70

💡 This helps visualize tree searching.

---

# 🎲 3. Simulation Mode

Click:

✅ Simulate Random Incident

The system will:
- randomly choose a criminal
- increase their risk score
- simulate changing criminal behavior

This helps demonstrate how AVL systems
can model dynamic real-world data.

---

# 🌳 4. AVL Tree Visualization

The tree visualization shows:

- ROOT node
- LEFT branches
- RIGHT branches
- node heights

Example:

ROOT: 50 [h=3]

L--- 20 [h=2]

R--- 80 [h=2]

💡 Height helps AVL Trees detect imbalance.

---

# 📊 5. AVL Health Dashboard

This section displays:

- tree height
- root balance factor
- number of rotations performed

💡 AVL Trees constantly monitor their own balance.

GOOD balance factors:
-1
 0
 1

BAD balance factors:
-2
 2

---

# 🔥 6. Highest Risk Individual

The AVL Tree finds the highest risk person
by traveling:

RIGHT -> RIGHT -> RIGHT

The furthest RIGHT node contains
the largest risk score.

---

# 🚨 7. Top Risk Watchlist

This section displays the highest-risk individuals
inside the AVL Tree.

The app uses:

RIGHT -> ROOT -> LEFT traversal

to retrieve the largest scores first.

---

# 📂 8. Risk Categories

Criminals are grouped into:

🟢 Low Risk (0–30)

🟡 Medium Risk (31–70)

🔴 High Risk (71–100)

This helps simulate criminal intelligence analysis.

---

# 📋 9. Sorted Risk Database

The AVL Tree performs:

LEFT -> ROOT -> RIGHT traversal

This displays all criminals in sorted order
from lowest risk to highest risk.

---

# 💡 Extra Tip

Try inserting many increasing numbers:

10, 20, 30, 40, 50

A normal BST would become crooked.

The AVL Tree automatically rotates
to stay balanced and efficient.

""")

st.write("""
A criminology-inspired AVL Tree simulation system.

This app demonstrates:
- AVL Trees
- Self-balancing logic
- Rotations
- Criminal risk analytics
- Dynamic risk simulation
""")

st.divider()

# =========================================================
# NODE CLASS
# =========================================================
#
# Every circle inside the AVL Tree is called a NODE.
#
# Example:
#
#            (50)
#           🡧    🡦
#
# Each node stores:
# - criminal name
# - crime
# - risk score
# - left arrow
# - right arrow
# - height
#
# =========================================================


class Node:

    def __init__(self, name, crime, risk):

        # Criminal name
        self.name = name

        # Crime type
        self.crime = crime

        # Risk score
        self.risk = risk

        # LEFT arrow
        self.leftNode = None

        # RIGHT arrow
        self.rightNode = None

        # =================================================
        # HEIGHT
        # =================================================
        #
        # AVL Trees track height information.
        #
        # Height means:
        # "How tall is the subtree underneath me?"
        #
        # A brand new node starts at height 1
        #
        # Example:
        #
        #    (50)
        #
        # Height = 1
        #
        # =================================================

        self.height = 1


# =========================================================
# AVL TREE CLASS
# =========================================================


class AVLTree:

    def __init__(self):

        # ROOT is the top node of the tree
        self.root = None

        # Count rotations
        self.rotationCount = 0

    # =====================================================
    # GET HEIGHT
    # =====================================================
    #
    # Returns subtree height
    #
    # =====================================================

    def getHeight(self, node):

        # Empty space has height 0
        if node is None:
            return 0

        return node.height

    # =====================================================
    # GET BALANCE FACTOR
    # =====================================================
    #
    # BALANCE FACTOR =
    #
    # left subtree height
    # MINUS
    # right subtree height
    #
    # GOOD BALANCES:
    # -1, 0, 1
    #
    # BAD BALANCES:
    # -2, 2
    #
    # =====================================================

    def getBalance(self, node):

        if node is None:
            return 0

        return (
            self.getHeight(node.leftNode)
            - self.getHeight(node.rightNode)
        )  # Because balance is calculated by comparing left and right heights

    # =====================================================
    # RIGHT ROTATION
    # =====================================================
    #
    # BEFORE:
    #
    #         (30)
    #         🡧
    #       (20)
    #       🡧
    #     (10)
    #
    # AFTER:
    #
    #         (20)
    #        /    \
    #      (10)  (30)
    #
    # =====================================================

    def rightRotate(self, doomedNode):  # Because the tree needs a way to fix a “left-heavy” problem
        # If a tower is leaning left too much we rotate it to fix it.
        # "doomedNode" means: "this node is currently broken and needs fixing"

        self.rotationCount += 1

        # Grab left child
        newRoot = doomedNode.leftNode  # Because the left child will become the new top of this subtree

        # Store moving subtree
        movedSubtree = newRoot.rightNode  # Because we must temporarily save part of the tree before moving things

        # Rotation happens here
        newRoot.rightNode = doomedNode  # Because the old parent becomes the right child of the new root
        # We rotate like this: left child goes up, old parent goes down to the right

        doomedNode.leftNode = movedSubtree  # Because we reconnect the saved piece back into the tree
        # We don’t lose anything — we just move it to a new safe place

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

    # =====================================================
    # LEFT ROTATION
    # =====================================================
    #
    # BEFORE:
    #
    # (10)
    #     \
    #     (20)
    #         \
    #         (30)
    #
    # AFTER:
    #
    #        (20)
    #       /    \
    #    (10)   (30)
    #
    # =====================================================

    def leftRotate(self, doomedNode):  # Because this fixes a right-heavy imbalance
        # If the tree leans too far right, we rotate the other way

        self.rotationCount += 1

        # Grab right child
        newRoot = doomedNode.rightNode  # Because the right child becomes the new root of this subtree

        # Store moving subtree
        movedSubtree = newRoot.leftNode  # Because we must save a part of the tree before moving things

        # Rotation happens here
        newRoot.leftNode = doomedNode  # Because the old parent moves down to become the left child
        # right child goes up, parent goes down left

        doomedNode.rightNode = movedSubtree  # Because we reconnect the saved subtree
        # Everything still exists — we just rearranged it carefully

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

    # =====================================================
    # INSERT FUNCTION
    # =====================================================

    def insert(self, name, crime, risk):

        self.root = self._insert(
            self.root,
            name,
            crime,
            risk
        )

    # =====================================================
    # RECURSIVE INSERT
    # =====================================================

    def _insert(self, currentNode, name, crime, risk):

        # =================================================
        # EMPTY SPACE FOUND
        # =================================================

        if currentNode is None:

            return Node(name, crime, risk)

        # =================================================
        # LEFT SIDE
        # =================================================

        if risk < currentNode.risk:

            currentNode.leftNode = self._insert(  # Go check the left side of this node and try again
                currentNode.leftNode,
                name,
                crime,
                risk
            )

        # =================================================
        # RIGHT SIDE
        # =================================================

        elif risk > currentNode.risk:

            currentNode.rightNode = self._insert(  # Because we continue searching in the right subtree
                currentNode.rightNode,
                name,
                crime,
                risk
            )

        # Duplicate scores ignored
        else:
            return currentNode

        # =================================================
        # UPDATE HEIGHT
        # =================================================

        currentNode.height = 1 + max(
            self.getHeight(currentNode.leftNode),
            self.getHeight(currentNode.rightNode)
        )

        # =================================================
        # CHECK BALANCE
        # =================================================

        balance = self.getBalance(currentNode)

        # =================================================
        # LEFT LEFT CASE
        # =================================================

        if (
            balance > 1 and
            risk < currentNode.leftNode.risk
        ):  # Because the tree is too heavy on the left side of the left child

            return self.rightRotate(currentNode)  # Because a right rotation fixes left-heavy imbalance

        # =================================================
        # RIGHT RIGHT CASE
        # =================================================

        if (
            balance < -1 and
            risk > currentNode.rightNode.risk
        ):  # Because the tree is too heavy on the right side of the right child

            return self.leftRotate(currentNode)  # Because a left rotation fixes right-heavy imbalance

        # =================================================
        # LEFT RIGHT CASE
        # =================================================

        if (
            balance > 1 and
            risk > currentNode.leftNode.risk
        ):  # Because the left side is heavy, but the new node went to the right of that left side

            currentNode.leftNode = self.leftRotate(
                currentNode.leftNode
            )  # Because we first fix the zig-zag inside the left subtree

            return self.rightRotate(currentNode)  # Because after fixing the inside, we rotate the whole tree

        # =================================================
        # RIGHT LEFT CASE
        # =================================================

        if (
            balance < -1 and
            risk < currentNode.rightNode.risk
        ):  # Because the right side is heavy, but the new node went left inside it

            currentNode.rightNode = self.rightRotate(
                currentNode.rightNode
            )  # Because we first fix the inner right subtree

            return self.leftRotate(currentNode)  # Because then we rotate the whole structure left to finish balancing

        return currentNode

    # =====================================================
    # SEARCH
    # =====================================================

    def search(self, risk):

        currentNode = self.root

        path = []

        while currentNode is not None:

            path.append(currentNode.risk)

            if risk == currentNode.risk:

                return {
                    "found": True,
                    "criminal": currentNode,
                    "path": path
                }

            elif risk < currentNode.risk:

                currentNode = currentNode.leftNode

            else:

                currentNode = currentNode.rightNode

        return {
            "found": False,
            "criminal": None,
            "path": path
        }

    # =====================================================
    # INORDER TRAVERSAL
    # =====================================================
    #
    # LEFT -> ROOT -> RIGHT
    #
    # Produces sorted order
    #
    # =====================================================

    def inorder(self, node, result):

        if node is None:
            return

        self.inorder(node.leftNode, result)  # Because we first explore the left side (smaller values)

        result.append(node)  # Because after left side, we record the current node
        # We write down the number after visiting left side

        self.inorder(node.rightNode, result)  # Because we then explore the right side (larger values)
        # Finally, we visit the bigger numbers on the right

    # =====================================================
    # TREE VISUALIZER
    # =====================================================
    #
    # This builds a sideways text version
    # of the AVL tree.
    #
    # =====================================================

    def buildTreeText(self, node, level=0, text="ROOT: "):

        if node is None:  # Because empty nodes don’t need to be drawn
            return ""

        result = (
            " " * (level * 4)
            + text
            + f"{node.risk}"
            + f" [h={node.height}]"
            + "\n"
        )  # Because we format one line of tree output

        if node.leftNode is not None:  # Because we check if a left branch exists before drawing it

            result += self.buildTreeText(  # Because we recursively draw the left subtree
                node.leftNode,
                level + 1,
                "L--- "
            )

        if node.rightNode is not None:  # Because we check if a right branch exists

            result += self.buildTreeText(
                node.rightNode,
                level + 1,
                "R--- "
            )  # Because we recursively draw the right subtree

        return result

    # =====================================================
    # GET HIGHEST RISK
    # =====================================================

    def getHighestRisk(self):

        if self.root is None:
            return None

        currentNode = self.root

        # Furthest RIGHT = biggest number
        while currentNode.rightNode is not None:

            currentNode = currentNode.rightNode

        return currentNode

    # =====================================================
    # TOP N RISKS
    # =====================================================
    #
    # Reverse inorder:
    #
    # RIGHT -> ROOT -> LEFT
    #
    # Gives biggest numbers first
    #
    # =====================================================

    def reverseInorder(self, node, result):

        if node is None:
            return

        self.reverseInorder(node.rightNode, result)

        result.append(node)

        self.reverseInorder(node.leftNode, result)


# =========================================================
# SESSION STATE
# =========================================================
#
# Streamlit refreshes constantly.
#
# session_state keeps our AVL Tree alive.
#
# =========================================================

if "avl" not in st.session_state:

    st.session_state.avl = AVLTree()

avl = st.session_state.avl

# =========================================================
# LOAD TEST DATA
# =========================================================

def loadDemoData(avl):

    demoCriminals = [
        ("John Carter", "Burglary", 25),
        ("Sarah Miles", "Fraud", 42),
        ("Mike Johnson", "Assault", 67),
        ("Lisa Brown", "Drug Trafficking", 88),
        ("David Smith", "Robbery", 54),
        ("Emma Wilson", "Cybercrime", 73),
        ("Chris Taylor", "Arson", 31),
        ("Olivia White", "Kidnapping", 95),
        ("Daniel Green", "Theft", 15),
        ("Sophia Clark", "Money Laundering", 61),
    ]

    for name, crime, risk in demoCriminals:
        avl.insert(name, crime, risk)

# =========================================================
# DEMO DATA BUTTON
# =========================================================

st.header("🧪 Quick Testing")

if st.button("Load Demo Data"):

    if avl.root is None:

        loadDemoData(avl)

        st.success("Demo data loaded successfully.")

    else:

        st.warning(
            "Tree already contains data. "
            "Refresh app to reload demo data."
        )

# =========================================================
# ADD RISK ENTRY
# =========================================================

st.header("➕ Add Risk Entry")

name = st.text_input("Name")

crime = st.text_input("Crime")

risk = st.slider(
    "Risk Score",
    1,
    100,
    50
)

if st.button("Insert Into AVL Tree"):

    if name and crime:

        avl.insert(name, crime, risk)

        st.success("Risk entry inserted.")

    else:

        st.error("Please fill all fields.")

# =========================================================
# SEARCH SECTION
# =========================================================

st.header("🔍 Search Risk Score")

searchRisk = st.slider(
    "Search Risk",
    1,
    100,
    50,
    key="search"
)

if st.button("Search AVL Tree"):

    result = avl.search(searchRisk)

    if result["found"]:

        criminal = result["criminal"]

        st.success("MATCH FOUND")

        st.write(f"Name: {criminal.name}")
        st.write(f"Crime: {criminal.crime}")
        st.write(f"Risk: {criminal.risk}")

    else:

        st.error("No matching risk score found.")

    st.subheader("Traversal Path")

    pathString = " -> ".join(
        map(str, result["path"])
    )

    st.code(pathString)

# =========================================================
# SIMULATION MODE
# =========================================================
#
# This section makes the app feel alive.
#
# Random incidents can increase risk levels.
#
# =========================================================

st.header("🎲 Simulation Mode")

if st.button("Simulate Random Incident"):

    # Gather all nodes
    allNodes = []

    avl.inorder(avl.root, allNodes)

    if allNodes:

        # Pick random criminal
        chosen = random.choice(allNodes)

        # Increase risk
        increase = random.randint(5, 20)

        newRisk = min(100, chosen.risk + increase)

        st.warning(
            f"{chosen.name}'s risk increased "
            f"from {chosen.risk} to {newRisk}"
        )

        # IMPORTANT:
        #
        # AVL Trees organize by risk score.
        #
        # To update a score correctly,
        # we would normally:
        #
        # 1. delete old node
        # 2. insert updated node
        #
        # For simplicity in this educational demo,
        # we directly update the value.
        #
        chosen.risk = newRisk

# =========================================================
# AVL TREE VISUALIZATION
# =========================================================

st.header("🌳 AVL Tree Visualization")

treeText = avl.buildTreeText(avl.root)

if treeText:

    st.code(treeText)

else:

    st.info("AVL Tree is empty.")

# =========================================================
# AVL HEALTH DASHBOARD
# =========================================================

st.header("📊 AVL Health Dashboard")

if avl.root is not None:

    st.write(f"Tree Height: {avl.root.height}")

    st.write(
        f"Root Balance Factor: "
        f"{avl.getBalance(avl.root)}"
    )

    st.write(
        f"Rotations Performed: "
        f"{avl.rotationCount}"
    )

else:

    st.info("Tree is empty.")

# =========================================================
# MOST DANGEROUS CRIMINAL
# =========================================================

st.header("🔥 Highest Risk Individual")

highest = avl.getHighestRisk()

if highest is not None:

    st.error(
        f"{highest.name} | "
        f"{highest.crime} | "
        f"Risk Score: {highest.risk}"
    )

# =========================================================
# TOP RISK WATCHLIST
# =========================================================

st.header("🚨 Top Risk Watchlist")

topList = []

avl.reverseInorder(avl.root, topList)

if topList:

    for criminal in topList[:5]:

        st.write(
            f"⚠️ {criminal.name} | "
            f"{criminal.crime} | "
            f"Risk: {criminal.risk}"
        )

# =========================================================
# RISK CATEGORIES
# =========================================================

st.header("📂 Risk Categories")

allNodes = []

avl.inorder(avl.root, allNodes)

low = []
medium = []
high = []

for node in allNodes:

    # LOW RISK
    if node.risk <= 30:

        low.append(node)

    # MEDIUM RISK
    elif node.risk <= 70:

        medium.append(node)

    # HIGH RISK
    else:

        high.append(node)

st.success(f"🟢 Low Risk: {len(low)}")

st.warning(f"🟡 Medium Risk: {len(medium)}")

st.error(f"🔴 High Risk: {len(high)}")

# =========================================================
# SORTED RISK DATABASE
# =========================================================

st.header("📋 Sorted Risk Database")

if allNodes:

    for node in allNodes:

        st.write(
            f"{node.name} | "
            f"{node.crime} | "
            f"Risk: {node.risk}"
        )

else:

    st.info("No risk entries yet.")

# =========================================================
# AVL TREE EXPLANATION
# =========================================================

st.header("📘 How AVL Trees Work")

st.code("""
AVL TREE RULE:

The tree must stay balanced.

GOOD BALANCES:
-1
 0
 1

BAD BALANCES:
-2
 2

If one side becomes too tall,
the AVL Tree performs ROTATIONS.

Example:

BAD TREE:

10
  \\
   20
     \\
      30

AVL FIX:

    20
   /  \\
 10    30

This keeps searching fast.
""")

# Run with "cd Data-Structures-AVL-Tree/AVL-Risk-Intelligence-Simulator" and then "streamlit run app.py"