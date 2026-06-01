# ABOUT: A graph-based criminology visualization app that models gang alliances and rivalries through interactive
# network analysis.
# Built with: Python, Streamlit, NetworkX, and PyVis

# =========================================================
# IMPORT TOOLS
# =========================================================

# Streamlit helps us build websites with Python
import streamlit as st

# NetworkX helps us create and study graphs
# A graph is made of circles (nodes) and lines (edges)
import networkx as nx

# PyVis helps us draw beautiful interactive graphs
from pyvis.network import Network

# Temporary files help us save graph drawings safely
import tempfile

# This lets Streamlit display custom HTML content
import streamlit.components.v1 as components


# =========================================================
# PAGE SETUP
# =========================================================

# This changes the browser tab title
# and makes the app use the full screen width
st.set_page_config(
    page_title="Gang Territory Conflict Predictor",
    layout="wide"
)


# =========================================================
# APP TITLE
# =========================================================

# Main title shown at the top of the app
st.title("🕸️ Gang Territory Conflict Predictor")

# Small explanation under the title
st.caption(
    "A graph-based criminology app that shows alliances and rivalries between gangs."
)


# =========================================================
# HOW TO USE THIS APP
# =========================================================

st.subheader("📘 HOW TO USE THIS APP")

st.markdown("""
### Welcome Detective!

This app works like a relationship map.

Each gang is shown as a **circle**.

Connections between gangs are shown as **lines**.

---

## 🟢 Green Lines
Green means two gangs are allies.

They work together or support each other.

---

## 🔴 Red Lines
Red means two gangs are rivals.

They are enemies or competitors.

---

## 🧠 What This App Teaches
This app teaches how graphs work in computer science.

A graph is made of:
- Nodes → circles
- Edges → lines between circles

---

## ✍️ What You Can Do
- Add gangs
- Connect gangs
- Choose ally or rival relationships
- Explore the network map
- Discover the most connected gangs

---

## 🎯 Goal
Try building different gang networks and see how relationships spread across the city!
""")


# =========================================================
# CREATE A GRAPH
# =========================================================

# Streamlit refreshes often.
# Session state helps us remember data after refreshes.

# If we do NOT already have a graph saved...
# Streamlit refreshes constantly | Without memory, the graph would disappear every time the page updates
if "graph" not in st.session_state:  # Do we already have a saved graph?

    # Create a new empty graph
    # nx.Graph() creates an undirected graph
    # Undirected means:
    # If A connects to B,
    # then B also connects to A
    st.session_state.graph = nx.Graph()  # The app needs an empty graph at the beginning
    # It’s like creating an empty friendship map

# Save the graph into a shorter variable name
G = st.session_state.graph # Because typing: "st.session_state.graph" repeatedly is annoying

# =========================================================
# LOAD DEMO GANG NETWORK
# =========================================================

def loadDemoGangs(G):

    # -----------------------------
    # Add gangs (nodes)
    # -----------------------------
    gangs = [
        "Northside Kings",
        "East Block Hustlers",
        "South City Mafia",
        "West End Rebels",
        "Downtown Syndicate",
        "Iron Serpents",
        "Crimson Cartel",
        "Neon Vipers"
    ]

    for gang in gangs:
        G.add_node(gang)

    # -----------------------------
    # Add alliances (green edges)
    # -----------------------------
    alliances = [
        ("Northside Kings", "East Block Hustlers"),
        ("South City Mafia", "West End Rebels"),
        ("Downtown Syndicate", "Iron Serpents"),
        ("Crimson Cartel", "Neon Vipers"),
    ]

    for g1, g2 in alliances:
        G.add_edge(
            g1,
            g2,
            relationship="ally",
            color="green"
        )

    # -----------------------------
    # Add rivalries (red edges)
    # -----------------------------
    rivalries = [
        ("Northside Kings", "South City Mafia"),
        ("East Block Hustlers", "West End Rebels"),
        ("Downtown Syndicate", "Crimson Cartel"),
        ("Iron Serpents", "Neon Vipers"),
        ("Northside Kings", "Crimson Cartel"),
        ("South City Mafia", "Iron Serpents"),
    ]

    for g1, g2 in rivalries:
        G.add_edge(
            g1,
            g2,
            relationship="rival",
            color="red"
        )

# =========================================================
# QUICK TEST DATA
# =========================================================

st.sidebar.subheader("🧪 Demo Mode")

if st.sidebar.button("Load Gang Network Demo"):

    # Optional: clear old graph first
    G.clear()

    loadDemoGangs(G)

    st.sidebar.success("Demo gang network loaded!")

# =========================================================
# SIDEBAR MENU
# =========================================================

# The sidebar is the menu on the left side
st.sidebar.header("⚙️ Control Panel")


# =========================================================
# ADD A GANG
# =========================================================

st.sidebar.subheader("➕ Add A Gang")

# Text box where users type a gang name
new_gang = st.sidebar.text_input("Gang Name")

# Button to add the gang
if st.sidebar.button("Add Gang"):

    # Make sure the text box is not empty
    if new_gang:

        # Check if the gang already exists
        if new_gang not in G.nodes():

            # Add the gang as a node
            G.add_node(new_gang)

            # Show success message
            st.sidebar.success(f"{new_gang} added successfully!")

        else:  # The app needs to warn users about duplicates
            st.sidebar.warning("That gang already exists.")

    else:
        st.sidebar.error("Please type a gang name.")


# =========================================================
# CONNECT TWO GANGS
# =========================================================

st.sidebar.subheader("🔗 Connect Gangs")

# Turn all graph nodes into a list
# Dropdown menus need a normal list
gang_list = list(G.nodes()) # This takes all gangs from the graph and turns them into a list users can choose from

# We need at least 2 gangs before creating connections
# Because you need at least 2 gangs to create a connection
# One gang alone cannot connect to itself
if len(gang_list) >= 2:

    # Dropdown menu for choosing first gang
    gang1 = st.sidebar.selectbox(
        "Choose First Gang",
        gang_list
    )

    # Dropdown menu for choosing second gang
    gang2 = st.sidebar.selectbox(
        "Choose Second Gang",
        gang_list,
        index=1
    )

    # Radio buttons let users choose one option
    relationship = st.sidebar.radio(
        "Relationship Type",
        ["ally", "rival"]
    )

    # Button to create the connection
    if st.sidebar.button("Create Connection"):

        # Prevent gangs from connecting to themselves
        if gang1 != gang2:

            # Green for allies
            # Red for rivals
            edge_color = "green" if relationship == "ally" else "red"

            # Add an edge (line) between gangs
            # This creates the actual connection line between gangs
            G.add_edge(
                gang1,
                gang2,

                # Save extra information inside the edge
                relationship=relationship,  # The app wants to remember what kind of relationship this is
                color=edge_color  # The graph visualization needs to know which color to draw
            )

            st.sidebar.success("Connection created!")

        else:
            st.sidebar.error(
                "A gang cannot connect to itself."
            )

else:
    st.sidebar.info(
        "Add at least 2 gangs before creating connections."
    )


# =========================================================
# NETWORK STATISTICS
# =========================================================

# Create 2 columns side-by-side
col1, col2 = st.columns(2)


# =========================================================
# LEFT COLUMN
# =========================================================

with col1:

    st.subheader("📊 Network Statistics")

    # Count total gangs
    total_gangs = len(G.nodes())

    # Count total connections
    total_connections = len(G.edges())

    # Display the information
    st.write(f"Total Gangs: {total_gangs}")
    st.write(f"Total Connections: {total_connections}")


# =========================================================
# RIGHT COLUMN
# =========================================================

with col2:

    st.subheader("⭐ Most Connected Gangs")

    # Only calculate if gangs exist
    if len(G.nodes()) > 0:

        # Degree means:
        # "How many connections does this node have?"
        degrees = dict(G.degree())

        # Sort gangs from most connected to least connected
        sorted_gangs = sorted(
            degrees.items(),

            # x[1] means:
            # look at the connection count
            key=lambda x: x[1],

            # reverse=True means highest first
            reverse=True
        )

        # Show each gang and its connection count
        for gang, count in sorted_gangs:

            st.write(
                f"{gang}: {count} connections"
            )

    else:
        st.write("No gangs added yet.")


# =========================================================
# GRAPH VISUALIZATION TITLE
# =========================================================

st.subheader("🕸️ Gang Relationship Map")


# =========================================================
# CREATE VISUAL NETWORK
# =========================================================

# Create a PyVis network object
net = Network(

    # Height of the graph window
    height="700px",

    # Width uses full screen
    width="100%",

    # Background color
    bgcolor="#111111",

    # Text color
    font_color="white"
)


# =========================================================
# ADD NODES TO VISUAL GRAPH
# =========================================================

# Loop through every gang
for node in G.nodes():  # The app must draw every gang one-by-one

    # Degree means number of connections
    degree = G.degree(node)  # The app wants to know how connected this gang is

    # More connected gangs become larger
    size = 20 + (degree * 5)

    # Add the node to the visual graph
    net.add_node(  # This actually draws the circle onto the graph

        # Internal node ID
        node,

        # Text label shown on screen
        label=node,  # Users need to see the gang name beside the circle

        # Circle size
        size=size,

        # Circle color
        color="#00ccff"
    )


# =========================================================
# ADD EDGES TO VISUAL GRAPH
# =========================================================

# Loop through all graph edges
for source, target, data in G.edges(data=True):  # The app must draw every connection line

    # Get the saved edge color
    edge_color = data["color"]

    # Add line to visual graph
    net.add_edge(

        # Starting node
        source,

        # Ending node
        target,

        # Line color
        color=edge_color,

        # Small popup text when hovering ("Ally" or "Rvial")
        title=data["relationship"]
    )


# =========================================================
# GRAPH PHYSICS
# =========================================================

# Physics makes the graph move naturally
# This helps stop circles from overlapping
# Graphs can become tangled messes
# Barnes-Hut physics helps circles spread apart naturally
# Like magnets pushing each other
net.barnes_hut()


# =========================================================
# SAVE GRAPH AS HTML
# =========================================================

# Create a temporary HTML file
# PyVis saves graphs as HTML files
temp_file = tempfile.NamedTemporaryFile(
    delete=False,  # the app still needs the file after creating it
    suffix=".html"
)

# Save graph into the temporary file
net.save_graph(temp_file.name)  # This saves the graph drawing into the temporary HTML file


# =========================================================
# DISPLAY GRAPH INSIDE STREAMLIT
# =========================================================

# Open the saved HTML file
with open(temp_file.name, "r", encoding="utf-8") as file:

    # Read all HTML code
    html_data = file.read()

# Display HTML inside Streamlit
# This actually places the graph webpage inside the Streamlit app
components.html(
    html_data,
    height=700
)


# =========================================================
# CONNECTION LIST
# =========================================================

st.subheader("📋 Current Connections")


# Only show connections if edges exist
if len(G.edges()) > 0:

    # Loop through all edges
    for source, target, data in G.edges(data=True):

        # Get relationship type
        relation = data["relationship"]

        # Pick emoji based on relationship
        emoji = "🟢" if relation == "ally" else "🔴"

        # Show the relationship
        st.write(
            f"{emoji} {source} ↔ {target} ({relation})"
        )

else:
    st.write("No connections yet.")


# =========================================================
# EDUCATIONAL SECTION
# =========================================================

st.subheader("🎓 Learn About Graphs")

st.markdown("""
## What Is A Graph?

A graph is a way computers organize relationships.

Graphs are made of:
- Nodes → circles/things
- Edges → connections between things

---

## Real-World Examples
Graphs are used for:
- social media friends
- maps and GPS
- airline routes
- websites
- crime investigations

---

## What This App Models
This app models gang relationships inside a city.

The graph helps us understand:
- who is connected
- who has influence
- where rivalries exist
- how conflicts spread
""")


# =========================================================
# FOOTER
# =========================================================

# Horizontal line
st.markdown("---")


# Run with "cd Data-Structures-Graph/Gang-Territory-Conflict-Predictor" and then "streamlit run app.py"