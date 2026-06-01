# ABOUT: An educational graph visualization app that simulates criminal escape routes using weighted graphs while
# comparing Dijkstra’s and Bellman-Ford shortest-path algorithms in real time.
# Built with: Python, Streamlit, NetworkX, Matplpotlib

# =========================================================
# CRIME ESCAPE ROUTE ANALYZER
# =========================================================
#
# This Streamlit app teaches:
# - Weighted graphs
# - Dijkstra's algorithm
# - Bellman-Ford algorithm
# - Shortest path analysis
#
# The app is themed around criminology.
#
# A city is represented as a graph:
#
# Nodes  = city locations
# Edges  = roads between locations
# Weights = travel difficulty or travel time
#
# The app lets us:
# - Choose a criminal start location
# - Choose an escape destination
# - Visualize the city graph
# - Compare shortest-path algorithms
#
# IMPORTANT:
# This project is educational only.
#
# =========================================================


# =========================================================
# IMPORTS
# =========================================================
#
# Imports allow us to use tools created by other programmers.
#
# =========================================================

# Streamlit helps us build web apps using Python
import streamlit as st

# Random lets us choose random locations
import random

# Math gives us access to infinity
import math

# Heapq helps Dijkstra work efficiently
import heapq  # Dijkstra’s algorithm needs a smart waiting line.
# heapq helps the app always grab: the cheapest, closest, fastest path first

# NetworkX helps us create and draw graphs
import networkx as nx  # drawing graphs manually is hard.
# NetworkX is a graph helper library.
# It helps create: nodes, roads, connections, without building everything from scratch

# Matplotlib helps us draw pictures and charts
import matplotlib.pyplot as plt


# =========================================================
# PAGE SETTINGS
# =========================================================
#
# This changes the web page title and layout.
#
# =========================================================

st.set_page_config(
    page_title="Crime Escape Route Analyzer",
    layout="wide"
)


# =========================================================
# APP TITLE
# =========================================================

st.title("🚔 Crime Escape Route Analyzer")

st.markdown("""
Analyze criminal movement through a weighted city graph using:

- Dijkstra's Algorithm
- Bellman-Ford Algorithm

This project teaches weighted graphs and shortest-path algorithms visually.
""")


# =========================================================
# HOW TO USE THIS APP
# =========================================================

st.subheader("📘 HOW TO USE THIS APP")

st.markdown("""
### Welcome Detective!

This app simulates a city as a weighted graph.

---

## What You Will Learn

This app teaches:

- What weighted graphs are
- How shortest-path algorithms work
- How Dijkstra's algorithm finds routes
- How Bellman-Ford compares paths
- How travel costs affect routes

---

## What the Graph Means

### Nodes
Nodes represent locations in the city.

Examples:
- Downtown
- Harbor
- Subway Station
- Warehouse District

---

### Edges
Edges are roads connecting locations.

---

### Weights
Weights are numbers on roads.

They can represent:
- travel time
- traffic
- police activity
- road difficulty

Smaller weights are easier/faster roads.

---

## How To Use The App

### Step 1
Choose a starting location for the criminal.

---

### Step 2
Choose the escape destination.

---

### Step 3
Press the button:
"Analyze Escape Route"

---

### Step 4
The app will:
- calculate shortest paths
- compare algorithms
- display visited nodes
- show total travel costs

---

## Important Learning Idea

Both algorithms try to answer:

"What is the cheapest or shortest route?"

But they solve the problem differently.

---

## Dijkstra's Algorithm

Dijkstra:
- always explores the cheapest path first
- works very well with positive weights

---

## Bellman-Ford Algorithm

Bellman-Ford:
- repeatedly improves paths
- can even handle negative weights
- is usually slower than Dijkstra

---

## Educational Goal

This app helps you:
- understand graph theory
- understand shortest-path algorithms
- see algorithms visually
- compare algorithm behavior

Enjoy exploring the city graph!
""")


# =========================================================
# GRAPH CLASS
# =========================================================
#
# A class is like a blueprint.
#
# We use it to create graph objects.
#
# =========================================================

class Graph:

    # -----------------------------------------------------
    # CONSTRUCTOR
    # -----------------------------------------------------
    #
    # This automatically runs when we create a graph.
    #
    # -----------------------------------------------------
    def __init__(self):

        # This dictionary stores all graph connections.
        #
        # Example:
        #
        # {
        #   "Downtown": [("Harbor", 4)]
        # }
        #
        self.adjacencyList = {}  # This dictionary is the map of the city

    # -----------------------------------------------------
    # ADD NODE
    # -----------------------------------------------------
    #
    # This creates a new location in the graph.
    #
    # -----------------------------------------------------
    def insertNode(self, node):

        # Only add the node if it does not already exist
        if node not in self.adjacencyList:

            # Create an empty list of connections
            # Every location needs a list of roads
            self.adjacencyList[node] = []  # At first the list is empty because no roads exist yet

    # -----------------------------------------------------
    # ADD CONNECTION
    # -----------------------------------------------------
    #
    # This creates a road between two locations.
    #
    # weight = travel difficulty
    #
    # -----------------------------------------------------
    def insertConnection(self, point1, point2, weight):

        # Prevent invalid connections
        if point1 == point2:  # A road from a place to itself makes no sense here
            return

        # Add connection from point1 to point2
        self.adjacencyList[point1].append((point2, weight))  # point1 needs to remember it can travel to point2

        # Add reverse connection
        #
        # This creates an UNDIRECTED graph.
        #
        self.adjacencyList[point2].append((point1, weight))  # Roads work both directions

    # -----------------------------------------------------
    # DIJKSTRA ALGORITHM
    # -----------------------------------------------------
    #
    # Finds shortest path using:
    # "always explore cheapest path first"
    #
    # -----------------------------------------------------
    def dijkstra(self, start, end):

        # Store shortest distances
        distances = {}

        # Store previous nodes
        # We need breadcrumbs
        previous = {}  # This remembers: "Which node brought us here?" so we can rebuild the final path later

        # Set all distances to infinity
        for node in self.adjacencyList:  # We must visit every node to prepare distance tracking

            distances[node] = math.inf  # At first we assume every place is infinitely far away. Until we discover
            # better routes

            previous[node] = None  # Initially no node has a parent node. We haven’t explored anything yet

        # Distance to starting node is 0
        distances[start] = 0  # The starting place is zero distance away from itself. You’re already standing there

        # Priority queue
        #
        # Format:
        # (distance, node)
        #
        priorityQueue = [(0, start)]  # Dijkstra needs a “next places to explore” list. The start node goes first with
        # distance 0

        # Track visit order
        visitedOrder = []  # The app wants to show which nodes were visited

        # Continue while queue has items
        while priorityQueue:  # The algorithm keeps working while there are still places to explore

            # Remove smallest-distance item
            # Because we want the cheapest location first.
            # heappop removes the smallest-distance item.
            currentDistance, currentNode = heapq.heappop(priorityQueue)

            # Save visited node
            visitedOrder.append(currentNode)  # We want to remember the order we explored nodes

            # Stop early if we reached goal
            if currentNode == end:
                break

            # Check all neighbors
            for neighbor, weight in self.adjacencyList[currentNode]:  # We need to check every nearby road

                # Calculate possible new distance
                # traveling farther adds travel cost.
                # This calculates:
                # "What would the total cost be if we used this road?"
                newDistance = currentDistance + weight

                # If shorter path found
                # we only care about better routes.
                # If the new route is cheaper, replace the old one.
                if newDistance < distances[neighbor]:

                    # Update shortest distance
                    distances[neighbor] = newDistance  # we found a shorter route. So we update the score.

                    # Remember previous node
                    previous[neighbor] = currentNode  # we need to remember how we reached that node. These are the
                    # breadcrumbs.

                    # Add to priority queue
                    # Because the neighbor should now be explored later.
                    # It gets added into the waiting line.
                    heapq.heappush(
                        priorityQueue,
                        (newDistance, neighbor)
                    )

        # Rebuild final path
        path = []  # We need a list to store the final route

        current = end  # Path rebuilding starts at the destination

        # Move backward through previous nodes
        while current is not None:  # We walk backward through breadcrumbs until no parent exists

            path.append(current)  # We add each node into the route

            current = previous[current]  # We move backward one step

        # Reverse path into correct order
        path.reverse()

        return path, distances[end], visitedOrder
        # Because the function needs to give results back.
        # It returns: final route, total cost, visit order

    # -----------------------------------------------------
    # BELLMAN-FORD ALGORITHM
    # -----------------------------------------------------
    #
    # Bellman-Ford repeatedly improves paths.
    #
    # -----------------------------------------------------
    def bellmanFord(self, start, end):

        # Distance storage
        distances = {}

        # Previous node storage
        previous = {}

        # Set distances to infinity
        for node in self.adjacencyList:

            distances[node] = math.inf
            previous[node] = None

        # Starting node distance is 0
        distances[start] = 0

        # Track visit order
        visitedOrder = []

        # Repeat V-1 times
        #
        # V = number of vertices (nodes)
        #
        for i in range(len(self.adjacencyList) - 1):
        # Because Bellman-Ford improves paths repeatedly.
        # It loops many times to make sure all shortest paths are discovered

            # Visit every node
            for node in self.adjacencyList:

                visitedOrder.append(node)

                # Check neighbors
                for neighbor, weight in self.adjacencyList[node]:

                    # If shorter path found
                    if distances[node] + weight < distances[neighbor]:

                        # Update distance
                        distances[neighbor] = (
                            distances[node] + weight
                        )

                        # Save previous node
                        previous[neighbor] = node

        # Rebuild path
        path = []

        current = end

        while current is not None:

            path.append(current)

            current = previous[current]

        # Reverse into correct order
        path.reverse()

        return path, distances[end], visitedOrder


# =========================================================
# CREATE GRAPH
# =========================================================

cityGraph = Graph()


# =========================================================
# ADD CITY LOCATIONS
# =========================================================

locations = [
    "Downtown",
    "Harbor",
    "Warehouse",
    "Subway",
    "Airport",
    "Bridge",
    "Old Town",
    "Police HQ"
]

# Add each location to graph
for location in locations:
    cityGraph.insertNode(location)


# =========================================================
# ADD ROADS AND WEIGHTS
# =========================================================
#
# Smaller weights = easier/faster travel
#
# =========================================================

cityGraph.insertConnection("Downtown", "Harbor", 4)
cityGraph.insertConnection("Downtown", "Subway", 2)
cityGraph.insertConnection("Harbor", "Warehouse", 5)
cityGraph.insertConnection("Subway", "Warehouse", 1)
cityGraph.insertConnection("Subway", "Airport", 7)
cityGraph.insertConnection("Warehouse", "Bridge", 3)
cityGraph.insertConnection("Bridge", "Airport", 2)
cityGraph.insertConnection("Old Town", "Bridge", 4)
cityGraph.insertConnection("Police HQ", "Downtown", 6)
cityGraph.insertConnection("Police HQ", "Old Town", 5)


# =========================================================
# SIDEBAR
# =========================================================
#
# Sidebar = left control panel
#
# =========================================================

st.sidebar.header("🎛 Control Panel")


# =========================================================
# START LOCATION SELECTOR
# =========================================================

startNode = st.sidebar.selectbox(
    "Choose Criminal Start Location",
    locations
)


# =========================================================
# DESTINATION SELECTOR
# =========================================================

endNode = st.sidebar.selectbox(
    "Choose Escape Destination",
    locations
)


# =========================================================
# RANDOM SCENARIO BUTTON
# =========================================================

if st.sidebar.button("🎲 Generate Random Scenario"):

    # Randomly choose different nodes
    startNode = random.choice(locations)

    endNode = random.choice(locations)

    while startNode == endNode:
        endNode = random.choice(locations)

    st.sidebar.success(
        f"Random Scenario: {startNode} ➜ {endNode}"
    )


# =========================================================
# ANALYZE BUTTON
# =========================================================

analyzeButton = st.sidebar.button(
    "🚨 Analyze Escape Route"
)


# =========================================================
# DRAW GRAPH FUNCTION
# =========================================================
#
# This creates the visual graph image.
#
# =========================================================

def drawGraph(graph, shortestPath):

    # Create NetworkX graph object
    G = nx.Graph()

    # Add graph edges
    for node in graph.adjacencyList:

        for neighbor, weight in graph.adjacencyList[node]:

            G.add_edge(node, neighbor, weight=weight)

    # Create figure
    plt.figure(figsize=(10, 7))

    # Generate positions
    pos = nx.spring_layout(G, seed=42)  # Nodes need screen positions. Spring layout spreads nodes nicely like magnets
    # pushing apart

    # Draw normal nodes
    nx.draw_networkx_nodes(
        G,
        pos,
        node_color="skyblue",
        node_size=2500
    )

    # Draw labels
    nx.draw_networkx_labels(
        G,
        pos,
        font_size=10,
        font_weight="bold"
    )

    # Draw edges
    nx.draw_networkx_edges(
        G,
        pos,
        edge_color="gray",
        width=2
    )

    # Draw edge labels (weights)
    edgeLabels = nx.get_edge_attributes(G, 'weight')

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edgeLabels
    )

    # Highlight shortest path
    pathEdges = []

    # Build path edge list
    for i in range(len(shortestPath) - 1):

        pathEdges.append(
            (shortestPath[i], shortestPath[i + 1])
        )

    # Draw shortest path in bright green
    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=pathEdges,
        edge_color="lime",
        width=5
    )

    # Remove axis numbers
    plt.axis("off")

    # Display graph in Streamlit
    st.pyplot(plt)


# =========================================================
# GET WEIGHTS ALONG PATH
# =========================================================

def getWeights(graph, path):  # The app wants to show which road weights were used

    weights = []

    for i in range(len(path) - 1):

        currentNode = path[i]  # We need the current location while walking through the path

        nextNode = path[i + 1]  # We also need the next location

        # Find matching edge
        for neighbor, weight in graph.adjacencyList[currentNode]:

            if neighbor == nextNode:

                weights.append(weight)  # Matching road weights should be saved

    return weights


# =========================================================
# RUN ANALYSIS
# =========================================================

if analyzeButton:

    # Prevent same-node analysis
    if startNode == endNode:

        st.error(
            "Start and destination cannot be the same."
        )

    else:

        # =================================================
        # RUN DIJKSTRA
        # =================================================

        dijkstraPath, dijkstraDistance, dijkstraVisited = (
            cityGraph.dijkstra(startNode, endNode)
        )

        # =================================================
        # RUN BELLMAN-FORD
        # =================================================

        bellmanPath, bellmanDistance, bellmanVisited = (
            cityGraph.bellmanFord(startNode, endNode)
        )

        # =================================================
        # GET WEIGHT LISTS
        # =================================================

        dijkstraWeights = getWeights(
            cityGraph,
            dijkstraPath
        )

        bellmanWeights = getWeights(
            cityGraph,
            bellmanPath
        )

        # =================================================
        # GRAPH VISUALIZATION
        # =================================================

        st.header("🗺 City Graph Visualization")

        drawGraph(cityGraph, dijkstraPath)

        # =================================================
        # RESULTS COLUMNS
        # =================================================

        col1, col2 = st.columns(2)

        # =================================================
        # DIJKSTRA COLUMN
        # =================================================

        with col1:

            st.subheader("🟢 Dijkstra Results")

            st.write("### Shortest Path")
            st.success(" ➜ ".join(dijkstraPath))

            st.write("### Weights Used")
            st.info(" + ".join(map(str, dijkstraWeights)))

            st.write("### Total Distance")
            st.warning(dijkstraDistance)

            st.write("### Nodes Visited")
            st.write(" ➜ ".join(dijkstraVisited))

        # =================================================
        # BELLMAN-FORD COLUMN
        # =================================================

        with col2:

            st.subheader("🔵 Bellman-Ford Results")

            st.write("### Shortest Path")
            st.success(" ➜ ".join(bellmanPath))

            st.write("### Weights Used")
            st.info(" + ".join(map(str, bellmanWeights)))

            st.write("### Total Distance")
            st.warning(bellmanDistance)

            st.write("### Nodes Visited")
            st.write(" ➜ ".join(bellmanVisited))

        # =================================================
        # ALGORITHM COMPARISON
        # =================================================

        st.header("📊 Algorithm Comparison")

        st.table({
            "Algorithm": [
                "Dijkstra",
                "Bellman-Ford"
            ],

            "Distance": [
                dijkstraDistance,
                bellmanDistance
            ],

            "Visited Nodes": [
                len(dijkstraVisited),
                len(bellmanVisited)
            ]
        })


# =========================================================
# EDUCATIONAL SECTION
# =========================================================

st.header("🧠 Educational Notes")

with st.expander("What is a Weighted Graph?"):

    st.markdown("""
A weighted graph is a network where:

- Nodes represent locations
- Edges represent roads
- Weights represent travel costs

Smaller weights are cheaper or faster paths.
""")


with st.expander("How Does Dijkstra Work?"):

    st.markdown("""
Dijkstra's algorithm:

1. Starts at one node
2. Explores the cheapest path first
3. Gradually builds the shortest route

It works best with positive weights.
""")


with st.expander("How Does Bellman-Ford Work?"):

    st.markdown("""
Bellman-Ford repeatedly checks whether:

"A shorter path has been found."

It keeps improving distances step-by-step.

Unlike Dijkstra:
Bellman-Ford can also handle negative weights.
""")




# Run with "cd Data-Structures-Weighted-Graph/Crime-Escape-Route-Analyzer" and then "streamlit run app.py"