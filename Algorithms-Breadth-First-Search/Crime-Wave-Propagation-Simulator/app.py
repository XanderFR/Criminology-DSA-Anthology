# ABOUT: An interactive web application that simulates and visualizes how criminal influence propagates across
# interconnected city neighborhoods, utilizing the Breadth-First Search (BFS) algorithm to model level-by-level wave
# expansion.
# Built with: Python, Streamlit

import streamlit as st
from collections import deque  # BFS needs a special waiting line called a queue

# =========================================================
# PAGE SETUP
# =========================================================

st.set_page_config(page_title="Crime Wave Propagation Simulator", layout="centered")

st.title("🌊 Crime Wave Propagation Simulator (BFS)")


# =========================================================
# MEMORY (SESSION STATE)
# =========================================================

# This is where we store our "neighborhood network"
# Think of it like a city map inside the computer.
if "graph" not in st.session_state:
    st.session_state.graph = {}  # If the graph doesn’t exist yet, this creates an empty graph

# This stores BFS results so we can step through them
if "bfs_result" not in st.session_state:
    st.session_state.bfs_result = []

# This keeps track of our step-by-step position
if "step_index" not in st.session_state:  # The app checks if it remembers which BFS step the user is currently on
    st.session_state.step_index = 0

# =========================================================
# CRIME WAVE PROPAGATION SIMULATOR (BFS EDITION)
# =========================================================

"""
This app shows how something (like crime influence)
can spread across neighborhoods like a wave.

We use BFS (Breadth First Search) because:
- BFS spreads level by level
- just like waves spreading outward in water
"""

# =========================================================
# ⚡ QUICK TEST NETWORK GENERATOR (BFS READY MAP)
# =========================================================

st.subheader("⚡ Quick Test Setup")

st.markdown("""
Click this button to instantly generate a full crime wave network.

This is useful for:
- testing BFS quickly
- avoiding manual node entry
- seeing full wave propagation immediately
""")


# =========================================================
# 🧠 FUNCTION: BUILD FULL TEST CITY NETWORK
# =========================================================

def generate_test_network():
    """
    This builds a full "city graph" automatically.

    Think of it like loading a saved crime case file
    instead of manually writing everything.
    """

    graph = {}

    # =========================================================
    # 🏁 START NODE (ORIGIN OF CRIME WAVE)
    # =========================================================
    graph["Downtown Core"] = [
        "East Station District",
        "West Market Zone",
        "North Residential Block"
    ]

    # =========================================================
    # 🟡 FIRST WAVE SPREAD
    # =========================================================

    graph["East Station District"] = [
        "Industrial Yard",
        "Bus Terminal Area"
    ]

    graph["West Market Zone"] = [
        "Night Entertainment Strip",
        "Parking Complex West"
    ]

    graph["North Residential Block"] = [
        "School District Zone",
        "Community Park Area"
    ]

    # =========================================================
    # 🔴 SECOND WAVE SPREAD
    # =========================================================

    graph["Industrial Yard"] = [
        "Shipping Dock Area"
    ]

    graph["Bus Terminal Area"] = []

    graph["Night Entertainment Strip"] = [
        "Luxury Hotel District"
    ]

    graph["Parking Complex West"] = []

    graph["School District Zone"] = []

    graph["Community Park Area"] = [
        "Suburban Edge Zone"
    ]

    # =========================================================
    # 🔵 FINAL WAVE ENDPOINTS
    # =========================================================

    graph["Shipping Dock Area"] = []
    graph["Luxury Hotel District"] = []
    graph["Suburban Edge Zone"] = []

    return graph


# =========================================================
# 🚀 BUTTON: INSTANTLY BUILD FULL NETWORK
# =========================================================

if st.button("⚡ Generate Test Network Instantly"):

    # We overwrite whatever the user built with a full dataset
    st.session_state.graph = generate_test_network()

    # Reset BFS progress so simulation starts fresh
    st.session_state.bfs_result = []
    st.session_state.step_index = 0

    st.success("Test network generated successfully! You can now run BFS.")


# =========================================================
# HOW TO USE THIS APP
# =========================================================

st.subheader("📘 HOW TO USE THIS APP")

st.markdown("""
This simulator shows how “influence” spreads like a wave across neighborhoods.

### 🧠 What you're building
- Each node = a neighborhood
- Connections = nearby influence routes
- BFS = spreading outward level-by-level

### 🎮 Steps
1. Add neighborhoods
2. Connect them together
3. Choose a starting point
4. Run BFS simulation
5. Watch the wave spread step-by-step

### 🌊 What BFS means here
BFS = “spread to closest neighbors first, then move outward”
""")


# =========================================================
# NODE INPUT (BUILD THE CITY MAP)
# =========================================================

st.subheader("➕ Add Neighborhood Connection")

# User enters neighborhood name
node = st.text_input("Neighborhood Name")

# Choose which neighborhood it connects to
parent_options = ["None (Create Start Node)"] + list(st.session_state.graph.keys())
parent = st.selectbox("Connect From", parent_options)


# =========================================================
# ADD NODE BUTTON (BUILDING THE GRAPH)
# =========================================================

if st.button("Add Neighborhood"):

    if node.strip() == "":
        st.warning("Please enter a neighborhood name.")
    else:

        # If graph is empty OR user chooses root
        if parent == "None (Create Start Node)":
            st.session_state.graph[node] = []
        else:
            # If parent exists, we create a connection
            if parent in st.session_state.graph:
                st.session_state.graph[parent].append(node)

            # Ensure new node exists in graph too
            if node not in st.session_state.graph:
                st.session_state.graph[node] = []

        st.success(f"Added '{node}' to the city network.")


# =========================================================
# SHOW CURRENT NETWORK
# =========================================================

st.subheader("🧩 Current Neighborhood Network")

if st.session_state.graph:
    # Loops through every node and its neighbors.
    # k = key (node)
    # v = value (neighbors)
    # Like reading every road on the city map
    for k, v in st.session_state.graph.items():
        st.markdown(f"**🏘️ {k}** → {v}")
else:
    st.info("No neighborhoods added yet.")


# =========================================================
# BFS FUNCTION (THE WAVE SPREAD ENGINE)
# =========================================================

def bfs(start):
    """
    BFS = Breadth First Search

    Imagine dropping a stone in water:
    - first ripple (neighbors)
    - then next ripple
    - then next wave outward
    """

    visited = []  # Stores places already explored. Prevents infinite revisits. Like marking rooms you already searched

    queue = deque()  # Creates the BFS waiting line

    queue.append(start)  # Places the starting node into the queue

    while queue:  # Keep going while the queue still has nodes
        current = queue.popleft()  # Removes the FRONT (left) item from the queue

        if current not in visited:  # Prevents revisiting the same node, Without this, loops could happen forever
            visited.append(current)  # Marks the node as explored

            # Add neighbors (wave spreads outward)
            for neighbor in st.session_state.graph.get(current, []):
                # Gets all neighboring nodes.
                #
                # .get(current, []) safely returns:
                # -neighbors if node exists
                # -empty list if it doesn’t
                #
                # Like asking: "Which roads leave this neighborhood?"
                queue.append(neighbor)  # Adds neighbors into the BFS waiting line

    return visited  # Returns the final BFS visit order


# =========================================================
# RUN BFS SIMULATION
# =========================================================

st.subheader("🌊 Run Crime Wave Simulation")

start_node = st.selectbox(
    "Start Neighborhood (Outbreak Point)",
    list(st.session_state.graph.keys()) if st.session_state.graph else []
    # If graph exists: show node names
    #
    # Otherwise: show empty list
    #
    # Prevents errors
)

if st.button("Start BFS Wave"):

    if not st.session_state.graph:  # Checks if the graph is empty
        st.warning("Add neighborhoods first.")
    else:
        st.session_state.bfs_result = bfs(start_node)  # Runs BFS and stores the result
        st.session_state.step_index = 0


# =========================================================
# STEP-BY-STEP WAVE VISUALIZATION
# =========================================================

st.subheader("📡 Wave Spread Tracker")

if st.button("Next Wave Step ➡️"):

    if st.session_state.step_index < len(st.session_state.bfs_result):  # Checks whether more BFS steps remain

        node = st.session_state.bfs_result[st.session_state.step_index]  # Gets the current BFS node to display

        st.markdown(f"### 🌊 Wave reached: {node}")  # Displays which neighborhood the wave just reached

        st.info("This neighborhood is now influenced by the spread.")

        st.progress((st.session_state.step_index + 1) / len(st.session_state.bfs_result))
        # Updates the progress bar.
        # This calculates: how far through BFS we are

        st.session_state.step_index += 1  # Moves to the next BFS step

    else:
        st.success("Wave has fully spread across the network 🧠🌊")  # Tells the user BFS is complete


# =========================================================
# RESET SYSTEM
# =========================================================

st.subheader("🔄 Reset Simulation")

if st.button("Clear Network"):

    # We wipe the entire city map clean
    st.session_state.graph = {}
    st.session_state.bfs_result = []
    st.session_state.step_index = 0

    st.success("Network reset. Ready for a new simulation.")

# Run with "cd Algorithms-Breadth-First-Search/Crime-Wave-Propagation-Simulator" and then "streamlit run app.py"
