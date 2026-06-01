# ABOUT: A Streamlit app that simulates crime events in Montreal neighborhoods and visualizes safety levels using
# insertion sort and an interactive heatmap.
# Built with: Python, Streamlit, Pandas, Pydeck

# We import Streamlit so we can build a web app easily
import streamlit as st

# We import pandas so we can handle tables of data
import pandas as pd

# We import pydeck so we can make maps and heatmaps
import pydeck as pdk

# We import random so we can randomly pick crime types and neighborhoods
import random

# -------------------------------
# 🏙️ FAKE MONTREAL NEIGHBORHOODS
# -------------------------------

# We create a list of neighborhoods in Montreal
neighborhoods = [
    {"name": "Ville-Marie", "lat": 45.5017, "lon": -73.5673, "score": 0},
    {"name": "Plateau-Mont-Royal", "lat": 45.5300, "lon": -73.5800, "score": 0},
    {"name": "Montréal-Nord", "lat": 45.6000, "lon": -73.6333, "score": 0},
    {"name": "Verdun", "lat": 45.4630, "lon": -73.5690, "score": 0},
    {"name": "Côte-des-Neiges", "lat": 45.4945, "lon": -73.6289, "score": 0},
    {"name": "Outremont", "lat": 45.5207, "lon": -73.6146, "score": 0},
    {"name": "Westmount", "lat": 45.4857, "lon": -73.5965, "score": 0},
    {"name": "Rosemont–La Petite-Patrie", "lat": 45.5417, "lon": -73.5975, "score": 0},
    {"name": "Ahuntsic-Cartierville", "lat": 45.5560, "lon": -73.6625, "score": 0},
    {"name": "Saint-Laurent", "lat": 45.5000, "lon": -73.7100, "score": 0}
]

# -------------------------------
# 🎲 FAKE CRIME TYPES
# -------------------------------

# We create fake crime types with severity levels
crime_types = {
    "theft": 1,        # small problem
    "burglary": 2,     # medium problem
    "assault": 3       # serious problem
}

# -------------------------------
# 🧮 FUNCTION: UPDATE SCORE
# -------------------------------

# This function adds crime to a neighborhood
def update_score(neighborhood, crime_type):
    # We increase the score depending on crime severity
    # neighborhood["score"] → get the current score
    # crime_types[crime_type] → look up how serious the crime is
    neighborhood["score"] += crime_types[crime_type]

# -------------------------------
# 🔁 INSERTION SORT FUNCTION
# -------------------------------

# This sorts neighborhoods from most dangerous to safest
def insertion_sort(data):
    # We loop through each item starting from second one because one item alone (the first one) is already "sorted"
    for i in range(1, len(data)):
        # We pick the current neighborhood
        # We grab the current neighborhood we want to place correctly
        key = data[i]

        # We look at the previous item
        # We want to compare with the item BEFORE the current one
        j = i - 1

        # We move items if they have lower score
        # We keep moving while: 1) We are still inside the list 2) The previous neighborhood has a LOWER score
        # This helps sort from: Highest crime to Lowest crime
        while j >= 0 and data[j]["score"] < key["score"]:
            # We shift the safer neighborhood forward
            # We move the safer neighborhood forward to make room
            data[j + 1] = data[j]
            j -= 1  # We move one step backward and keep checking

        # We place the current one in correct position
        # Now we place the neighborhood into the correct spot
        data[j + 1] = key

    # We return sorted list
    return data

# -------------------------------
# 🎲 GENERATE RANDOM CRIME EVENT
# -------------------------------

def generate_crime():
    # We pick a random neighborhood
    n = random.choice(neighborhoods)

    # We pick a random crime type
    c = random.choice(list(crime_types.keys()))

    # We return both
    return n, c

# -------------------------------
# 🧠 STREAMLIT UI START
# -------------------------------

# This sets the title shown in the browser tab
st.set_page_config(
    page_title="Crime Hotspot Ranking System"
)

# This sets the title of the web app
st.title("🚨 Crime Hotspot Ranking System")

# This shows a short description
st.write("This app simulates crime data and ranks Montreal neighborhoods using insertion sort.")

# -------------------------------
# 📘 HOW TO USE THIS APP
# -------------------------------

st.markdown("""
## 📘 How to Use This App

### Step 1: Generate Crime Data
- Click the **"Generate Fake Crime Event"** button
- This will create random crime events across neighborhoods
- Each click adds MORE crime (it stacks)

---

### Step 2: View the Rankings
- Look at the **Crime Hotspot Ranking table**
- Neighborhoods are sorted from:
  - 🔥 Most dangerous (top)
  - 🌿 Safest (bottom)

---

### Step 3: Understand the Map
- The heatmap shows crime intensity:
  - 🔴 Brighter areas = more crime
  - 🔵 Darker areas = less crime
- Hover your mouse over a location to see its score

---

### Step 4: Read Insights
- The app tells you:
  - 🔥 The most dangerous neighborhood
  - 🌿 The safest neighborhood

---

💡 How the system works:
- Each crime adds points to a neighborhood
- More serious crimes add MORE points
- The app uses **Insertion Sort** to rank areas from highest to lowest

---

💡 Try this:
- Click the button multiple times
- Watch how rankings and the map change
""")

st.divider()

# -------------------------------
# ⚡ GENERATE FAKE DATA BUTTON
# -------------------------------

# If user clicks button, we generate new crimes
if st.button("Generate Fake Crime Event"):

    # We create 20 fake events
    for _ in range(20):

        # We generate a random crime
        n, c = generate_crime()

        # We update the score
        update_score(n, c)

    # We tell user data updated
    st.success("Fake crime data generated!")

# -------------------------------
# 🔁 SORT NEIGHBORHOODS
# -------------------------------

# We sort neighborhoods by danger level using a copy of neighborhoods, otherwise original list gets sorted (BAD)
sorted_neighborhoods = insertion_sort(neighborhoods.copy())

# -------------------------------
# 📊 SHOW RANKING TABLE
# -------------------------------

# We convert list into table format
df = pd.DataFrame(sorted_neighborhoods)

# We display table in Streamlit
st.subheader("📊 Crime Hotspot Ranking")
st.dataframe(df)

# -------------------------------
# 🗺️ CREATE HEATMAP DATA
# -------------------------------

# We create a dataframe for map points
# Pydeck likes table-style data too.
map_data = pd.DataFrame(neighborhoods)

# -------------------------------
# 🗺️ PYDECK HEATMAP
# -------------------------------

# We create a heatmap layer
# We are building one map layer, A layer is like one transparent sheet on a map
layer = pdk.Layer(
    "HeatmapLayer",              # type of map
    data=map_data,               # data source
    get_position=["lon", "lat"], # location / coordinates
    get_weight="score",          # crime intensity
    radiusPixels=60              # size of heat spots
)

# We set initial view of Montreal
# The map needs a camera position
view_state = pdk.ViewState(
    latitude=45.5017,
    longitude=-73.5673,
    zoom=10,  # We choose how zoomed in the map starts.
    pitch=40  # This tilts the map slightly for a 3D feeling
)

# We build the map
r = pdk.Deck(
    layers=[layer],  # The deck needs to know which map layers to show
    initial_view_state=view_state,  # The map needs starting camera settings
    tooltip={"text": "{name}: {score}"}  # Hovering should show information
)

# We show map in Streamlit
st.subheader("🗺️ Montreal Crime Heatmap")
st.pydeck_chart(r)  # This displays the actual map in the app

# -------------------------------
# 📈 SIMPLE INSIGHT SECTION
# -------------------------------

# We show the most dangerous area
worst = sorted_neighborhoods[0]

# We display it
st.warning(f"🔥 Highest crime area: {worst['name']} (Score: {worst['score']})")

# We show safest area
best = sorted_neighborhoods[-1]

# We display it
st.info(f"🌿 Safest area: {best['name']} (Score: {best['score']})")

# Run with "cd Algorithms-Insertion-Sort/Crime-Hotspot-Ranking-System" and then "streamlit run app.py"