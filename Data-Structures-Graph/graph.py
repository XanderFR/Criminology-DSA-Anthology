# Adjacent List uses array indexes to represent numbered nodes in a graph
class Graph:
    def __init__(self):
        self.numberOfNodes = 0
        # We will use a dictionary
        # vertex : [connections]
        # circled number : lines to other circled numbers
        self.adjacencyList = {}

    def insertNode(self, data):
        # {data: []}

        if data not in self.adjacencyList:
            self.adjacencyList[data] = []  # To store the circled number's connections
            self.numberOfNodes += 1
            return

        return "Node already exists"  # provide feedback for duplicate node insertion

    def insertConnection(self, point1, point2):

        # Example
        # {1: [2, 3],
        #  2: [1, 3],
        #  3: [1, 2]}

        # point1: [point2]
        # point2: [point1]

        # make sure both graph points exist before registering connection
        if point1 not in self.adjacencyList or point2 not in self.adjacencyList:
            return "One or both nodes do not exist"

        # prevent graph point from connecting to itself
        if point1 == point2:
            return "Node cannot connect to itself"

        # If point1 is not connected to point2
        # If point2 is not in point1's list
        # AND point1 is not already in point2's list
        if point2 not in self.adjacencyList[point1] and point1 not in self.adjacencyList[point2]:

            # Register point1----point2
            self.adjacencyList[point1].append(point2)

            # Register point2----point1
            self.adjacencyList[point2].append(point1)

            return

        return "Edge already exists"

    def showConnections(self):
        for node in self.adjacencyList:

            # Turn every node into a string and unite them with spaces in-between
            print(f"{node} --> {' '.join(map(str, self.adjacencyList[node]))}")


myGraph = Graph()

myGraph.insertNode(1)
myGraph.insertNode(2)
myGraph.insertNode(3)
myGraph.insertNode(4)

myGraph.insertConnection(1, 2)
myGraph.insertConnection(1, 3)
myGraph.insertConnection(2, 3)
myGraph.insertConnection(4, 1)

# duplicate edge now prevented safely
print(myGraph.insertConnection(1, 2))

# self-connection prevented
print(myGraph.insertConnection(1, 1))

# non-existent node connection prevented
print(myGraph.insertConnection(1, 99))

myGraph.showConnections()