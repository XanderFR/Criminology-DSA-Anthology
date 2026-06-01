# ABOUT: An interactive, Streamlit-powered cyber investigation platform that demonstrates tree-based data structures by
# utilizing Depth-First Search (DFS) to trace and analyze complex attack chains step-by-step.
# Built with: Python, Streamlit

import streamlit as st


# =========================================================
# PAGE SETUP
# =========================================================

st.set_page_config(page_title="Cyber Investigation Graph Builder", layout="centered")

st.title("🕵️ Cyber Investigation Graph Builder (DFS Engine)")


# =========================================================
# SESSION STATE (OUR DIGITAL MEMORY)
# =========================================================

# This is where we store ALL investigation nodes.
# Think of it like a detective notebook that never forgets anything.
if "nodes" not in st.session_state:
    st.session_state.nodes = {}

# This keeps track of the root node (the starting clue)
if "root" not in st.session_state:
    st.session_state.root = None


# =========================================================
# NODE STRUCTURE (ONE PIECE OF THE INVESTIGATION)
# =========================================================

class Node:
    """
    Each Node is like a clue in a crime investigation.

    Example:
    "Phishing Email", "Suspicious Login", "Stolen Password"
    """

    def __init__(self, name, description):
        self.name = name
        self.description = description

        # Children represent where this clue leads next
        self.children = []

# =========================================================
# CYBER INVESTIGATION GRAPH BUILDER
# (A DFS-powered investigation system)
# =========================================================

"""
This app is like a digital detective board.

Every node is a clue, suspect, or event.
DFS is the detective's method of following ONE lead deeply
before checking other leads.
"""

# =========================================================
# ⚡ QUICK TEST CASE GENERATOR (DFS INVESTIGATION TREE)
# =========================================================

st.subheader("⚡ Quick Test Case Setup")

st.markdown("""
Click this button to instantly generate a full cyber investigation case.

This helps you:
- test DFS instantly
- avoid manually adding nodes
- see a complete attack chain structure
""")


# =========================================================
# 🧠 FUNCTION: BUILD FULL INVESTIGATION TREE
# =========================================================

def generate_test_case():
    """
    This builds a full cyber attack investigation tree.

    Think of it like a detective loading a pre-built case file
    instead of manually collecting every clue.
    """

    # Root node
    root = Node(
        "Phishing Email Campaign",
        "Fake email sent pretending to be IT support."
    )

    # Level 1
    email_filter = Node(
        "Email Filter Triggered",
        "Security system flags suspicious email."
    )

    user_clicks = Node(
        "User Clicks Malicious Link",
        "Victim interacts with fake login page."
    )

    root.children.append(email_filter)
    root.children.append(user_clicks)

    # Level 2
    incident_report = Node(
        "User Reports Incident",
        "Victim reports suspicious behavior to IT."
    )

    creds_stolen = Node(
        "Credentials Stolen",
        "Login details captured by attacker."
    )

    user_clicks.children.append(incident_report)
    user_clicks.children.append(creds_stolen)

    # Level 3
    account_compromised = Node(
        "Account Compromised",
        "Attacker successfully logs into system."
    )

    creds_stolen.children.append(account_compromised)

    # Level 4
    privilege_escalation = Node(
        "Privilege Escalation",
        "Attacker gains admin-level access."
    )

    account_compromised.children.append(privilege_escalation)

    # Level 5
    data_exfiltration = Node(
        "Data Exfiltration",
        "Sensitive company data is stolen and exported."
    )

    privilege_escalation.children.append(data_exfiltration)

    return root

def register_nodes(node):
    if node is None:
        return

    st.session_state.nodes[node.name] = node

    for child in node.children:
        register_nodes(child)

# =========================================================
# 🚀 BUTTON: INSTANT CASE GENERATION
# =========================================================

if st.button("⚡ Generate Test Investigation Case"):

    root = generate_test_case()

    st.session_state.root = root
    st.session_state.nodes = {}

    register_nodes(root)

    st.success("Test investigation case loaded successfully!")

# =========================================================
# HOW TO USE THIS APP
# =========================================================

st.subheader("📘 HOW TO USE THIS APP")

st.markdown("""
This app lets you build a cyber investigation graph step-by-step.

### 🧠 What you're building
- Each node = a clue, suspect, or cyber event
- Connections = how clues lead to other clues
- DFS = how detectives follow one chain deeply

### 🎮 Steps
1. Add a root node (first clue)
2. Add child nodes (connected clues)
3. Build your investigation network
4. Run DFS to explore one path deeply

### 🕵️ What DFS means here
DFS = “Follow one clue chain all the way before switching to another”
""")


# =========================================================
# ADD NODE SECTION (THE USER BUILDS THE INVESTIGATION)
# =========================================================

st.subheader("➕ Add Investigation Node")

# User types the name of the clue
node_name = st.text_input("Clue / Node Name")

# User types description of what this clue means
node_desc = st.text_area("Clue Description")

# Choose parent node (where this clue attaches)
parent_options = ["None (Make Root)"] + list(st.session_state.nodes.keys())
parent_choice = st.selectbox("Attach To (Parent Node)", parent_options)


# =========================================================
# ADD BUTTON (WE BUILD THE GRAPH HERE)
# =========================================================

if st.button("Add Node"):

    # If no name, we don't allow empty clues
    if node_name.strip() == "":
        st.warning("Please enter a node name.")
    else:
        # We create a new "clue object"
        new_node = Node(node_name, node_desc)

        # If user chooses root
        if parent_choice == "None (Make Root)":  # It checks if you chose "None" from the drop-down menu, meaning this
            # clue is the very start of the whole mystery.

            # We set this as the starting point of investigation
            st.session_state.root = new_node  # It saves this new clue as the master starting point (root) of our
            # investigation.
            st.session_state.nodes[node_name] = new_node  # It logs the new clue into our detective notebook dictionary
            # so we can find it by its name later.

        else:  # If you didn't pick "None", it means you want to attach this clue to an old clue.
            # Attach to existing node
            parent_node = st.session_state.nodes[parent_choice]  # It looks inside our detective notebook to find that
            # old parent clue card you selected.

            # This is like saying:
            # "this clue leads to another clue"
            parent_node.children.append(new_node)  # It slips our brand new clue card into the pocket (children) of that
            # old parent clue card. Now they are connected!

            st.session_state.nodes[node_name] = new_node  # Just like before, it makes sure this new clue is written
            # down in our main detective notebook dictionary.

        st.success(f"Node '{node_name}' added to investigation.")


# =========================================================
# DISPLAY CURRENT INVESTIGATION GRAPH (TEXT VIEW)
# =========================================================

st.subheader("🧩 Current Investigation Nodes")

if st.session_state.nodes:
    for name, node in st.session_state.nodes.items():
        st.markdown(f"**🧠 {name}** → {node.description}")
else:
    st.info("No nodes added yet. Start building your investigation.")


# =========================================================
# DFS FUNCTION (THE INVESTIGATION ENGINE)
# =========================================================

def dfs(node, visited):  # This creates our Master Detective Strategy: Depth-First Search (DFS). It's a rule that says:
    # Follow ONE path as deep as it goes before looking at anything else.
    """
    DFS = Depth First Search

    Detective rule:
    Go deep into ONE chain of clues before exploring others.
    """

    if node is None:  # It checks, "Are we looking at a dead end?" If there is no clue here, it stops searching this
        # path.
        return visited  # It hands back the list of clues we've checked so far because we can't go any further here.

    # We "record" this clue in our investigation path
    visited.append(node)  # It writes down the current clue we are holding into our final "Investigation Path" list.

    # Now we explore deeper clues first
    for child in node.children:  # It looks inside the pocket of our current clue to find all the connected clues that
        # come next.
        dfs(child, visited)  # This is the magic part (recursion)! It calls the same detective rule on the connected
        # clue, forcing the detective to go deeper down this new rabbit hole before finishing the other options.

    return visited  # Once the detective has explored every single rabbit hole completely, it hands back the full,
    # ordered list of clues visited.


# =========================================================
# RUN DFS INVESTIGATION
# =========================================================

st.subheader("🔍 Run DFS Investigation")

if st.button("Start DFS Analysis"):

    if st.session_state.root is None:  # It checks if you forgot to create a starting clue. You can't start a hunt if
        # you don't know where to begin!
        st.warning("You need at least a root node to start DFS.")
    else:  # If we do have a starting clue, it's time to unleash our detective strategy.
        # Start investigation from root
        result = dfs(st.session_state.root, [])  # It kicks off our DFS strategy starting from our very first
        # clue (root), using an empty list [] to record the journey. It saves the final path into a variable called
        # result.

        st.markdown("### 🕵️ Investigation Path (DFS Order)")

        for i, node in enumerate(result):  # It loops through our final list of clues one by one, keeping track of what
            # step number we are on (i).

            st.markdown(f"#### Step {i+1}: {node.name}")
            st.write(node.description)

            st.progress((i + 1) / len(result))

            st.divider()


# =========================================================
# RESET SYSTEM (START OVER LIKE A NEW CASE FILE)
# =========================================================

st.subheader("🔄 Reset Investigation")

if st.button("Clear All Data"):

    st.session_state.nodes = {}
    st.session_state.root = None

    st.success("Investigation reset. New case ready.")

    st.rerun()

# Run with "cd Algorithms-Depth-First-Search/Cyber-Investigation-Graph-Builder" and then "streamlit run app.py"
