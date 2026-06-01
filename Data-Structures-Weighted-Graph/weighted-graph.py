# =========================================================
# WEIGHTED GRAPH LEARNING PROJECT
# =========================================================
#
# This project teaches:
# 1. What a weighted graph is
# 2. How Dijkstra's algorithm works
# 3. How Bellman-Ford works
# 4. How shortest paths are found
#
# A "graph" is made of:
# - Nodes (points/cities/places)
# - Edges (connections/roads)
#
# A "weighted graph" means:
# Every connection has a number called a WEIGHT.
#
# Example:
# A ---5--- B
#
# The weight could mean:
# - distance
# - time
# - cost
#
# In this project:
# - All weights are positive numbers
# - Two random nodes are chosen
# - BOTH algorithms solve the same problem
# - The path and weights are shown step-by-step
#
# =========================================================


# This lets us choose random nodes
import random

# This gives us access to a special "infinity" number
import math

# This helps Dijkstra always pick the smallest distance first
import heapq


# =========================================================
# GRAPH CLASS
# =========================================================
#
# A class is like a blueprint.
# It helps us create graph objects.
#
# =========================================================
class Graph:

    # -----------------------------------------------------
    # This function runs automatically when a new graph
    # object is created.
    # -----------------------------------------------------
    def __init__(self):

        # This dictionary stores the graph.
        #
        # Example:
        # {
        #   "A": [("B", 4), ("C", 2)]
        # }
        #
        # Meaning:
        # A connects to:
        # - B with weight 4
        # - C with weight 2
        #
        self.adjacencyList = {}

    # -----------------------------------------------------
    # ADD A NODE
    # -----------------------------------------------------
    def insertNode(self, node):

        # If the node does not already exist
        if node not in self.adjacencyList:

            # Create an empty list for connections
            self.adjacencyList[node] = []

    # -----------------------------------------------------
    # ADD A CONNECTION WITH A WEIGHT
    # -----------------------------------------------------
    def insertConnection(self, point1, point2, weight):

        # Make sure both nodes exist
        if point1 not in self.adjacencyList:
            return "First node does not exist"

        if point2 not in self.adjacencyList:
            return "Second node does not exist"

        # Prevent a node from connecting to itself
        if point1 == point2:
            return "A node cannot connect to itself"

        # Prevent negative or zero weights
        if weight <= 0:
            return "Weights must be positive numbers"

        # Add the connection BOTH ways
        #
        # This creates an UNDIRECTED graph.
        #
        # Example:
        # A <----> B
        #
        self.adjacencyList[point1].append((point2, weight))
        self.adjacencyList[point2].append((point1, weight))

    # -----------------------------------------------------
    # SHOW ALL CONNECTIONS
    # -----------------------------------------------------
    def showConnections(self):

        print("\n================ GRAPH CONNECTIONS ================\n")

        # Go through every node
        for node in self.adjacencyList:

            # Create a list to hold readable connections
            connectionList = []

            # Look at each neighbor and weight
            for neighbor, weight in self.adjacencyList[node]:

                # Make a nice readable string
                connectionList.append(f"{neighbor}(weight={weight})")

            # Print the node and all connections
            print(f"{node} --> {' , '.join(connectionList)}")

        print("\n===================================================\n")

    # -----------------------------------------------------
    # DIJKSTRA'S ALGORITHM
    # -----------------------------------------------------
    #
    # Dijkstra finds the shortest path using:
    # "Always visit the currently cheapest place first."
    #
    # It works GREAT when all weights are positive.
    #
    # -----------------------------------------------------
    def dijkstra(self, start, end):

        print("\nRunning Dijkstra's Algorithm...\n")

        # Store the shortest known distance to every node
        distances = {}

        # Store the previous node used to reach each node
        previous = {}

        # Set every node distance to infinity first
        for node in self.adjacencyList:
            distances[node] = math.inf
            previous[node] = None

        # Distance to the start node is 0
        distances[start] = 0

        # Priority queue:
        # (distance, node)
        #
        # Smallest distance comes out first.
        priorityQueue = [(0, start)]

        # Keep track of visited nodes
        visitedOrder = []

        # Continue while queue still has items
        while priorityQueue:

            # Get the node with the smallest distance
            currentDistance, currentNode = heapq.heappop(priorityQueue)

            # Save visit order
            visitedOrder.append(currentNode)

            # If we reached the goal, stop early
            if currentNode == end:
                break

            # Check every neighbor
            for neighbor, weight in self.adjacencyList[currentNode]:

                # Calculate new possible distance
                newDistance = currentDistance + weight

                # If this path is shorter
                if newDistance < distances[neighbor]:

                    # Save the better distance
                    distances[neighbor] = newDistance

                    # Remember how we got there
                    previous[neighbor] = currentNode

                    # Add neighbor to queue
                    heapq.heappush(priorityQueue, (newDistance, neighbor))

        # Build the final path
        path = []

        # Start from the end node
        current = end

        # Move backward through previous nodes
        while current is not None:
            path.append(current)
            current = previous[current]

        # Reverse the path so it goes start -> end
        path.reverse()

        # Return all useful information
        return path, distances[end], visitedOrder

    # -----------------------------------------------------
    # BELLMAN-FORD ALGORITHM
    # -----------------------------------------------------
    #
    # Bellman-Ford also finds shortest paths.
    #
    # Unlike Dijkstra:
    # - Bellman-Ford can handle negative weights
    #
    # But in THIS project:
    # - we only use positive weights
    #
    # Bellman-Ford works by repeatedly relaxing edges.
    #
    # "Relaxing" means:
    # "Can we find a cheaper path?"
    #
    # -----------------------------------------------------
    def bellmanFord(self, start, end):

        print("\nRunning Bellman-Ford Algorithm...\n")

        # Store shortest distances
        distances = {}

        # Store previous nodes
        previous = {}

        # Set all distances to infinity
        for node in self.adjacencyList:
            distances[node] = math.inf
            previous[node] = None

        # Start node distance is 0
        distances[start] = 0

        # Track visit order
        visitedOrder = []

        # Number of nodes
        numberOfNodes = len(self.adjacencyList)

        # Repeat V-1 times
        #
        # V means number of vertices (nodes)
        #
        for i in range(numberOfNodes - 1):

            # Go through every node
            for node in self.adjacencyList:

                # Save visit order
                visitedOrder.append(node)

                # Look at all neighbors
                for neighbor, weight in self.adjacencyList[node]:

                    # If a shorter path is found
                    if distances[node] + weight < distances[neighbor]:

                        # Update shortest distance
                        distances[neighbor] = distances[node] + weight

                        # Save previous node
                        previous[neighbor] = node

        # Build final path
        path = []

        # Start from the end node
        current = end

        # Move backward through previous nodes
        while current is not None:
            path.append(current)
            current = previous[current]

        # Reverse path into correct order
        path.reverse()

        # Return useful information
        return path, distances[end], visitedOrder


# =========================================================
# CREATE THE GRAPH
# =========================================================

myGraph = Graph()

# Add nodes
myGraph.insertNode("A")
myGraph.insertNode("B")
myGraph.insertNode("C")
myGraph.insertNode("D")
myGraph.insertNode("E")
myGraph.insertNode("F")

# =========================================================
# ADD CONNECTIONS
# =========================================================
#
# Format:
# insertConnection(node1, node2, weight)
#
# =========================================================

myGraph.insertConnection("A", "B", 4)
myGraph.insertConnection("A", "C", 2)
myGraph.insertConnection("B", "C", 1)
myGraph.insertConnection("B", "D", 5)
myGraph.insertConnection("C", "D", 8)
myGraph.insertConnection("C", "E", 10)
myGraph.insertConnection("D", "E", 2)
myGraph.insertConnection("D", "F", 6)
myGraph.insertConnection("E", "F", 3)

# Show the graph
myGraph.showConnections()

# =========================================================
# CHOOSE TWO RANDOM DIFFERENT NODES
# =========================================================

# Get all node names
allNodes = list(myGraph.adjacencyList.keys())

# Randomly choose a starting node
startNode = random.choice(allNodes)

# Randomly choose an ending node
endNode = random.choice(allNodes)

# Keep choosing until they are different
while startNode == endNode:
    endNode = random.choice(allNodes)

# Show chosen nodes
print(f"Random Start Node: {startNode}")
print(f"Random End Node:   {endNode}")

# =========================================================
# RUN DIJKSTRA
# =========================================================

dijkstraPath, dijkstraDistance, dijkstraVisited = myGraph.dijkstra(
    startNode,
    endNode
)

# =========================================================
# RUN BELLMAN-FORD
# =========================================================

bellmanPath, bellmanDistance, bellmanVisited = myGraph.bellmanFord(
    startNode,
    endNode
)

# =========================================================
# FUNCTION TO SHOW WEIGHTS ALONG A PATH
# =========================================================
def getWeightsAlongPath(graph, path):

    # Store weights in order
    weights = []

    # Go through path one step at a time
    for i in range(len(path) - 1):

        # Current node
        currentNode = path[i]

        # Next node
        nextNode = path[i + 1]

        # Search neighbors
        for neighbor, weight in graph.adjacencyList[currentNode]:

            # If correct neighbor found
            if neighbor == nextNode:

                # Save the weight
                weights.append(weight)

    return weights


# =========================================================
# GET WEIGHT SEQUENCES
# =========================================================

dijkstraWeights = getWeightsAlongPath(myGraph, dijkstraPath)
bellmanWeights = getWeightsAlongPath(myGraph, bellmanPath)

# =========================================================
# SHOW DIJKSTRA RESULTS
# =========================================================

print("\n===================================================")
print("DIJKSTRA RESULTS")
print("===================================================\n")

print("Visited Nodes:")
print(" -> ".join(dijkstraVisited))

print("\nShortest Path:")
print(" -> ".join(dijkstraPath))

print("\nWeights Used:")
print(" + ".join(map(str, dijkstraWeights)))

print(f"\nTotal Distance: {dijkstraDistance}")

# =========================================================
# SHOW BELLMAN-FORD RESULTS
# =========================================================

print("\n===================================================")
print("BELLMAN-FORD RESULTS")
print("===================================================\n")

print("Visited Nodes:")
print(" -> ".join(bellmanVisited))

print("\nShortest Path:")
print(" -> ".join(bellmanPath))

print("\nWeights Used:")
print(" + ".join(map(str, bellmanWeights)))

print(f"\nTotal Distance: {bellmanDistance}")

print("\n===================================================")
print("BOTH ALGORITHMS FINISHED")
print("===================================================\n")