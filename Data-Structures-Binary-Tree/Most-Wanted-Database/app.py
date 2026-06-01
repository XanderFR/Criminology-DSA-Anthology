# ABOUT: A web application that uses a Binary Search Tree (BST) to insert, search, sort, and remove criminals based on
# threat scores in real time.
# Built with: Python, Streamlit

# =========================================================
# MOST WANTED DATABASE (BST VERSION)
# STREAMLIT APP
# =========================================================
#
# This project uses a Binary Search Tree (BST)
# to organize criminals by THREAT SCORE.
#
# SMALLER threat scores go LEFT
# BIGGER threat scores go RIGHT
#
# Example:
#
#                (50)
#               /    \
#            (20)   (90)
#                    /
#                  (70)
#
# =========================================================

# STREAMLIT
# Streamlit helps us build a web app using Python
import streamlit as st

# =========================================================
# PAGE TITLE
# =========================================================

st.set_page_config(page_title="Most Wanted BST Database")

st.title("🚨 Most Wanted BST Database")
st.write("A Binary Search Tree (BST) criminal database")

# ---------------------------------------------------------
# HOW TO USE THIS APP (USER GUIDE SECTION)
# ---------------------------------------------------------
st.subheader("📘 How to Use This App")

st.markdown("""
Follow these simple steps to use the **Most Wanted BST Database**:

---

### 1. Add Criminal
- Enter the criminal’s **name**, **crime**, and **threat score**
- Click the **Insert Criminal** button
- The system will automatically place the criminal into the BST

💡 BST rule:
- Smaller threat scores go LEFT
- Bigger threat scores go RIGHT

---

### 2. Search Criminal
- Enter a **threat score**
- Click the **Search** button
- The app will traverse the BST step-by-step to find the criminal

You will also see:
- The **path taken** through the tree
- Whether the criminal was found or not

💡 Tip: Watch how the search moves LEFT and RIGHT like a “decision path”

---

### 3. Remove Criminal
- Enter the **threat score** of the criminal you want to delete
- Click the **Remove Criminal** button

The BST will automatically handle:
- Leaf nodes (no children)
- Nodes with one child
- Nodes with two children

💡 The tree will reconnect itself after deletion

---

### 4. Most Dangerous Criminal
- This section automatically shows the criminal with the **highest threat score**
- The app finds this by traveling **all the way to the RIGHT side of the BST**

💡 In a BST:
- The most dangerous criminal = the rightmost node

---

### 5. Criminal Database
- Displays all criminals in **sorted order**
- Uses inorder traversal:
  - LEFT → ROOT → RIGHT

This means:
- Lowest threat → highest threat

💡 Tip: This is the clean “sorted view” of your entire database

---

💡 **Extra Tip:** Try adding multiple criminals with different threat scores and then:
- search for them
- remove them
- watch how the tree structure changes in real time
""")

st.divider()

# =========================================================
# NODE CLASS
# =========================================================
#
# A NODE is a single box inside the BST.
#
# Example node:
#
#           (50)
#          🡧    🡦
#
# Every node stores:
# - criminal name
# - crime
# - threat score
# - left arrow
# - right arrow
#
# =========================================================

class Node:

    # __init__ runs automatically when creating a node
    def __init__(self, name, crime, threat):

        # Criminal name
        self.name = name

        # Criminal crime
        self.crime = crime

        # Threat score
        self.threat = threat

        # LEFT arrow
        # Starts by pointing to NOTHING
        self.leftNode = None

        # RIGHT arrow
        # Starts by pointing to NOTHING
        self.rightNode = None


# =========================================================
# BINARY SEARCH TREE CLASS
# =========================================================

class BinarySearchTree:

    def __init__(self):

        # ROOT is the top node of the tree
        #
        # At the start:
        #
        # ROOT
        #  🡣
        # None
        #
        self.root = None

    # =====================================================
    # INSERT FUNCTION
    # =====================================================
    #
    # Adds a criminal into the BST
    #
    # RULES:
    #
    # Smaller threat -> LEFT
    # Bigger threat -> RIGHT
    #
    # =====================================================

    def insert(self, name, crime, threat):

        # Create a brand new node
        newNode = Node(name, crime, threat)

        # If the tree is empty...
        if self.root is None:

            # ROOT points to newNode
            self.root = newNode

            return f"{name} added as ROOT node."

        # currentNode is our moving explorer marker
        currentNode = self.root

        # Loop forever until we insert the node
        while True:

            # =================================================
            # LEFT SIDE
            # =================================================
            #
            # If new threat score is SMALLER,
            # move LEFT
            #
            # =================================================

            if threat < currentNode.threat:

                # If LEFT arrow points to nothing...
                if currentNode.leftNode is None:

                    # Connect LEFT arrow to newNode
                    currentNode.leftNode = newNode

                    return f"{name} inserted LEFT of threat {currentNode.threat}"

                else:

                    # Move explorer marker LEFT
                    currentNode = currentNode.leftNode

            # =================================================
            # RIGHT SIDE
            # =================================================
            #
            # If new threat score is BIGGER,
            # move RIGHT
            #
            # =================================================

            elif threat > currentNode.threat:

                # If RIGHT arrow points to nothing...
                if currentNode.rightNode is None:

                    # Connect RIGHT arrow to newNode
                    currentNode.rightNode = newNode

                    return f"{name} inserted RIGHT of threat {currentNode.threat}"

                else:

                    # Move explorer marker RIGHT
                    currentNode = currentNode.rightNode

            # =================================================
            # DUPLICATE CHECK
            # =================================================
            #
            # BSTs usually avoid duplicate numbers
            #
            # =================================================

            else:
                return "Threat score already exists."

    # =====================================================
    # SEARCH FUNCTION
    # =====================================================
    #
    # Looks for a criminal using threat score
    #
    # =====================================================

    def search(self, threat):

        # Start from ROOT
        currentNode = self.root

        # This list stores our travel path
        traversalPath = []

        # Keep searching while currentNode exists
        while currentNode is not None:

            # Add current node to path list
            traversalPath.append(currentNode.threat)

            # TARGET FOUND
            if threat == currentNode.threat:

                return {
                    "found": True,
                    "criminal": currentNode,
                    "path": traversalPath
                }

            # TARGET SMALLER -> GO LEFT
            elif threat < currentNode.threat:

                currentNode = currentNode.leftNode

            # TARGET BIGGER -> GO RIGHT
            else:

                currentNode = currentNode.rightNode

        # If we reached None,
        # target does not exist
        return {
            "found": False,
            "criminal": None,
            "path": traversalPath
        }

    # =====================================================
    # FIND MAX THREAT
    # =====================================================
    #
    # In a BST:
    #
    # BIGGEST number is always found
    # by traveling RIGHT RIGHT RIGHT
    #
    # =====================================================

    def findMostDangerous(self):

        # Empty tree check
        if self.root is None:
            return None

        # Start from ROOT
        currentNode = self.root

        # Keep traveling RIGHT
        while currentNode.rightNode is not None:

            currentNode = currentNode.rightNode

        # Furthest RIGHT node = biggest threat
        return currentNode

    # =====================================================
    # INORDER TRAVERSAL
    # =====================================================
    #
    # LEFT -> ROOT -> RIGHT
    #
    # This displays numbers in SORTED ORDER
    #
    # =====================================================

    def inorder(self, node, result):

        # Stop if node points to nothing
        if node is None:
            return

        # Visit LEFT subtree first
        self.inorder(node.leftNode, result)

        # Visit current node
        result.append(
            f"🚨 {node.name} | Crime: {node.crime} | Threat: {node.threat}"
        )

        # Visit RIGHT subtree
        self.inorder(node.rightNode, result)

    # =====================================================
    # REMOVE FUNCTION
    # =====================================================
    #
    # Deletes a criminal node
    #
    # =====================================================

    def remove(self, threat):

        # Helper function
        #
        # This smaller function does the real deleting work
        #
        def removeNode(node, threat):

            # If node is empty...
            if node is None:
                return node

            # TARGET SMALLER -> GO LEFT
            if threat < node.threat:

                node.leftNode = removeNode(node.leftNode, threat)  # This recursively searches and updates the LEFT side

                return node

            # TARGET BIGGER -> GO RIGHT
            elif threat > node.threat:

                node.rightNode = removeNode(node.rightNode, threat)  # Recursively searches the RIGHT side

                return node

            # =================================================
            # TARGET FOUND
            # =================================================

            else:

                # =============================================
                # CASE 1:
                # NO CHILDREN
                # =============================================

                if node.leftNode is None and node.rightNode is None:

                    return None

                # =============================================
                # CASE 2:
                # RIGHT CHILD ONLY
                # =============================================

                elif node.leftNode is None:

                    return node.rightNode

                # =============================================
                # CASE 3:
                # LEFT CHILD ONLY
                # =============================================

                elif node.rightNode is None:

                    return node.leftNode

                # =============================================
                # CASE 4:
                # TWO CHILDREN
                # =============================================

                else:

                    # Find LEFTMOST node
                    # of RIGHT subtree

                    successor = node.rightNode

                    # Keep moving LEFT
                    while successor.leftNode is not None:

                        successor = successor.leftNode

                    # Copy replacement value
                    node.threat = successor.threat
                    node.name = successor.name
                    node.crime = successor.crime

                    # Delete duplicate successor node after copying
                    node.rightNode = removeNode(
                        node.rightNode,
                        successor.threat
                    )

                    return node

        # Start deleting from ROOT
        self.root = removeNode(self.root, threat)

        return f"Threat {threat} removed."


# =========================================================
# SESSION STATE
# =========================================================
#
# Streamlit refreshes constantly.
#
# session_state helps our BST survive refreshes.
#
# =========================================================

if "bst" not in st.session_state:

    st.session_state.bst = BinarySearchTree()

# Shortcut variable
bst = st.session_state.bst

# =========================================================
# LOAD DEMO DATA
# =========================================================

def loadDemoData(bst):

    demoCriminals = [
        ("John Carter", "Burglary", 50),
        ("Sarah Miles", "Fraud", 20),
        ("Mike Johnson", "Assault", 80),
        ("Lisa Brown", "Drug Trafficking", 10),
        ("David Smith", "Robbery", 30),
        ("Emma Wilson", "Cybercrime", 70),
        ("Chris Taylor", "Arson", 90),
        ("Olivia White", "Kidnapping", 60),
        ("Daniel Green", "Theft", 25),
        ("Sophia Clark", "Money Laundering", 85)
    ]

    for name, crime, threat in demoCriminals:

        bst.insert(
            name,
            crime,
            threat
        )

# =========================================================
# QUICK TEST DATA
# =========================================================

st.header("🧪 Quick Testing")

if st.button("Load Demo Criminals"):

    if bst.root is None:

        loadDemoData(bst)

        st.success(
            "10 demo criminals loaded."
        )

    else:

        st.warning(
            "Database already contains data."
        )

# =========================================================
# ADD CRIMINAL SECTION
# =========================================================

st.header("➕ Add Criminal")

# Text box for criminal name
name = st.text_input("Criminal Name")

# Text box for crime
crime = st.text_input("Crime")

# Number box for threat score
threat = st.number_input(
    "Threat Score",
    min_value=1,
    max_value=100,
    step=1
)

# Button
if st.button("Insert Criminal"):

    # Make sure boxes are filled
    if name and crime:

        message = bst.insert(name, crime, threat)

        st.success(message)

    else:

        st.error("Please fill all fields.")

# =========================================================
# SEARCH SECTION
# =========================================================

st.header("🔍 Search Criminal")

searchThreat = st.number_input(
    "Search Threat Score",
    min_value=1,
    max_value=100,
    step=1,
    key="searchbox"
)

if st.button("Search"):

    result = bst.search(searchThreat)

    # TARGET FOUND
    if result["found"]:

        criminal = result["criminal"]

        st.success("CRIMINAL FOUND")

        st.write(f"Name: {criminal.name}")
        st.write(f"Crime: {criminal.crime}")
        st.write(f"Threat: {criminal.threat}")

    # NOT FOUND
    else:

        st.error("Criminal not found.")

    # =====================================================
    # SHOW TRAVERSAL PATH
    # =====================================================

    st.subheader("Traversal Path")

    pathString = " -> ".join(map(str, result["path"]))

    st.code(pathString)

# =========================================================
# REMOVE SECTION
# =========================================================

st.header("❌ Remove Criminal")

removeThreat = st.number_input(
    "Threat Score To Remove",
    min_value=1,
    max_value=100,
    step=1,
    key="removebox"
)

if st.button("Remove Criminal"):

    result = bst.search(removeThreat)

    if result["found"]:

        st.success(
            bst.remove(removeThreat)
        )

    else:

        st.error(
            f"Threat score {removeThreat} not found."
        )

# =========================================================
# MOST DANGEROUS CRIMINAL
# =========================================================

st.header("🔥 Most Dangerous Criminal")

dangerous = bst.findMostDangerous()

if dangerous is not None:

    st.error(
        f"{dangerous.name} | "
        f"Crime: {dangerous.crime} | "
        f"Threat: {dangerous.threat}"
    )

else:

    st.info("Tree is empty.")

# =========================================================
# DISPLAY SORTED DATABASE
# =========================================================

st.header("📋 Criminal Database (Sorted Order)")

# Empty list
criminalList = []

# Fill list using inorder traversal
bst.inorder(bst.root, criminalList)

# If tree contains nodes...
if criminalList:

    # Display every criminal
    for criminal in criminalList:

        st.write(criminal)

# Empty tree
else:

    st.info("No criminals in database.")

# =========================================================
# SIMPLE TREE EXPLANATION
# =========================================================

st.header("🌳 How The BST Works")

st.code("""
Smaller threat scores go LEFT
Bigger threat scores go RIGHT

Example:

            (50)
           /    \\
        (20)   (90)
                /
              (70)

Search for 70:

50 -> RIGHT
90 -> LEFT
70 FOUND
""")

# Run with "cd Data-Structures-Binary-Tree/Most-Wanted-Database" and then "streamlit run app.py"