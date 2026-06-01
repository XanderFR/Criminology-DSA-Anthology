# ABOUT: An interactive Python and Streamlit police dispatch simulator that uses the Quicksort algorithm to prioritize
# emergency calls, assign patrol units, and visualize real-time dispatch analytics.
# Built with: Python, Streamlit, Pandas, Plotly

import streamlit as st
import pandas as pd  # The app needs Pandas to organize data into tables.
import random
import time
import plotly.express as px  # The app wants to draw charts and graphs.

# ---------------------------------------------------------
# POLICE DISPATCH PRIORITY SIMULATOR
# ---------------------------------------------------------
# This app simulates a 911 emergency dispatch center.
#
# Incoming emergency calls are:
# 1. Given a danger score
# 2. Sorted using the Quicksort algorithm
# 3. Assigned to available police units
#
# This project demonstrates:
# - Streamlit dashboard building
# - Quicksort algorithms
# - Emergency prioritization logic
# - Data visualization
# ---------------------------------------------------------


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------
# This changes the browser tab title and layout.
# ---------------------------------------------------------
st.set_page_config(
    page_title="Police Dispatch Priority Simulator",
    layout="wide"
)


# ---------------------------------------------------------
# APP TITLE
# ---------------------------------------------------------
st.title("🚓 Police Dispatch Priority Simulator")

st.markdown("""
## 📘 How to Use This App

### Step 1: Generate Emergency Calls
- Use the sidebar to choose:
  - Number of emergency calls
  - Number of available patrol units
  - Danger score settings

- Click **"Generate Emergency Calls"**

The app will create fake 911 incidents such as:
- Assaults
- Burglaries
- Armed robberies
- Active shooter situations

---

### Step 2: Understand the Priority System
Each emergency call receives a **Priority Score** based on:

- 🚨 Incident severity
- 🔫 Weapon involvement
- 🤕 Number of injuries
- ⚠ Ongoing threat level
- 👥 Number of suspects

💡 Higher score = more dangerous emergency

---

### Step 3: Adjust Dispatch Settings
Use the sidebar sliders to control how dangerous each factor is:

- Weapon Bonus
- Injury Bonus
- Ongoing Threat Bonus
- Extra Suspect Bonus

💡 Changing these settings changes which calls become highest priority!

---

### Step 4: Explore the Dispatch Queue
The app automatically:
- Scores each emergency call
- Sorts calls using the Quicksort algorithm
- Assigns police units to the highest-priority incidents first

The dispatch table shows:
- Incident type
- Location
- Priority score
- Dispatch status

---

### Step 5: Watch Quicksort in Action
Open the **Quicksort Visualization** section to see:

- 🎯 Which pivot was chosen
- 📂 How calls were split into groups
- 🔁 How Quicksort recursively sorts the emergencies

💡 This helps visualize how Quicksort works step-by-step.

---

### Step 6: Analyze the Charts
The charts help you understand:
- Which emergencies appear most often
- Which calls are most dangerous
- Which incidents received police units

---

💡 How the Algorithm Works:
- Quicksort chooses a pivot emergency call
- Calls with higher danger scores move above it
- Calls with lower scores move below it
- The process repeats until all calls are sorted

---

💡 Try This:
- Increase the injury bonus
- Lower the number of available patrol units
- Change the Quicksort pivot strategy
- Generate new emergencies and compare results!
""")

st.divider()

# ---------------------------------------------------------
# INCIDENT TYPES
# ---------------------------------------------------------
# Each incident type has a base danger score.
# Higher numbers = more dangerous.
# ---------------------------------------------------------
incident_types = {
    "Noise Complaint": 10,
    "Shoplifting": 20,
    "Traffic Dispute": 30,
    "Domestic Dispute": 50,
    "Burglary": 60,
    "Assault": 75,
    "Armed Robbery": 90,
    "Stabbing": 95,
    "Active Shooter": 100
}


# ---------------------------------------------------------
# LOCATIONS
# ---------------------------------------------------------
# Fake city areas where incidents can happen.
# ---------------------------------------------------------
locations = [
    "Downtown",
    "North District",
    "East Side",
    "West End",
    "Industrial Zone",
    "Old Port",
    "University Area",
    "South District"
]


# ---------------------------------------------------------
# SIDEBAR CONTROLS
# ---------------------------------------------------------
# The sidebar lets users control the simulation.
# ---------------------------------------------------------
st.sidebar.header("⚙ Simulation Controls")


# ---------------------------------------------------------
# NUMBER OF CALLS
# ---------------------------------------------------------
# This slider controls how many emergency calls
# should be generated.
# ---------------------------------------------------------
number_of_calls = st.sidebar.slider(
    "Number of Emergency Calls",
    min_value=5,
    max_value=50,
    value=15
)


# ---------------------------------------------------------
# AVAILABLE POLICE UNITS
# ---------------------------------------------------------
# These are the patrol units available to respond.
# ---------------------------------------------------------
available_units = st.sidebar.slider(
    "Available Patrol Units",
    min_value=1,
    max_value=10,
    value=3
)


# ---------------------------------------------------------
# SEVERITY WEIGHTS
# ---------------------------------------------------------
# These sliders change how dangerous each factor is.
# ---------------------------------------------------------
st.sidebar.subheader("Danger Score Weights")

weapon_weight = st.sidebar.slider(
    "Weapon Bonus",
    0,
    50,
    20
)

injury_weight = st.sidebar.slider(
    "Injury Bonus",
    0,
    30,
    15
)

threat_weight = st.sidebar.slider(
    "Ongoing Threat Bonus",
    0,
    50,
    25
)

suspect_weight = st.sidebar.slider(
    "Extra Suspect Bonus",
    0,
    15,
    5
)


# ---------------------------------------------------------
# PIVOT STRATEGY
# ---------------------------------------------------------
# Quicksort uses something called a pivot.
#
# The pivot is the item used to split the list.
# ---------------------------------------------------------
pivot_strategy = st.sidebar.selectbox(
    "Quicksort Pivot Strategy",
    [
        "First Element",
        "Last Element",
        "Random Element"
    ]
)


# ---------------------------------------------------------
# GENERATE BUTTON
# ---------------------------------------------------------
# When this button is pressed,
# fake emergency calls are generated.
# ---------------------------------------------------------
generate_button = st.sidebar.button("Generate Emergency Calls")


# ---------------------------------------------------------
# FUNCTION: CREATE RANDOM CALL
# ---------------------------------------------------------
# This function creates ONE fake emergency call.
#
# It randomly chooses:
# - incident type
# - location
# - injuries
# - weapon involvement
# - suspects
#
# Then it calculates a danger score.
# ---------------------------------------------------------
def create_random_call(call_number):

    # Randomly choose an incident type.
    incident = random.choice(list(incident_types.keys()))

    # Get the base danger score.
    base_score = incident_types[incident]

    # Randomly decide if a weapon is involved.
    weapon_involved = random.choice([True, False])

    # Random number of injuries.
    injuries = random.randint(0, 4)

    # Random number of suspects.
    suspects = random.randint(1, 5)

    # Randomly decide if danger is still active.
    ongoing_threat = random.choice([True, False])

    # Randomly choose a location.
    location = random.choice(locations)

    # -----------------------------------------------------
    # CALCULATE PRIORITY SCORE
    # -----------------------------------------------------
    # Start with the base score.
    # Then add danger bonuses.
    # -----------------------------------------------------
    priority_score = base_score

    # Add points if a weapon is involved.
    if weapon_involved:
        priority_score += weapon_weight

    # Add points for injuries.
    priority_score += injuries * injury_weight

    # Add points if danger is still happening.
    if ongoing_threat:
        priority_score += threat_weight

    # Add points for suspects.
    priority_score += suspects * suspect_weight

    # Create the emergency call dictionary.
    call = {
        "Call ID": f"C{1000 + call_number}",
        "Incident": incident,
        "Location": location,
        "Weapon": weapon_involved,
        "Injuries": injuries,
        "Suspects": suspects,
        "Ongoing Threat": ongoing_threat,
        "Priority Score": priority_score
    }

    # Return the completed call.
    return call


# ---------------------------------------------------------
# QUICKSORT VISUALIZATION STORAGE
# ---------------------------------------------------------
# This list stores Quicksort explanation steps.
# ---------------------------------------------------------
quicksort_steps = []


# ---------------------------------------------------------
# FUNCTION: GET PIVOT
# ---------------------------------------------------------
# This function chooses which item becomes the pivot.
# ---------------------------------------------------------
def get_pivot(calls):

    # First element pivot.
    if pivot_strategy == "First Element":
        return calls[0]

    # Last element pivot.
    elif pivot_strategy == "Last Element":
        return calls[-1]

    # Random pivot.
    else:
        return random.choice(calls)


# ---------------------------------------------------------
# FUNCTION: QUICKSORT
# ---------------------------------------------------------
# Quicksort is a fast sorting algorithm.
#
# HOW IT WORKS:
# 1. Choose a pivot
# 2. Split data into groups
# 3. Repeat on smaller groups
#
# This version sorts emergency calls
# from highest danger to lowest danger.
# ---------------------------------------------------------
def quicksort(calls):

    # -----------------------------------------------------
    # BASE CASE
    # -----------------------------------------------------
    # If the list has 0 or 1 item,
    # it is already sorted.
    # -----------------------------------------------------
    if len(calls) <= 1:
        return calls

    # Choose the pivot item.
    # The app picks the "leader" emergency
    pivot = get_pivot(calls)

    # Get the pivot score.
    # Because comparisons need the pivot’s score
    # The app checks how dangerous the leader is
    pivot_score = pivot["Priority Score"]

    # Create empty groups.
    # Quicksort splits items into groups
    # The app makes 3 baskets
    higher = []
    equal = []
    lower = []

    # -----------------------------------------------------
    # PARTITIONING
    # -----------------------------------------------------
    # Compare every call to the pivot.
    # -----------------------------------------------------
    # The app must inspect every emergency | The app looks at each emergency one by one
    for call in calls:

        # Get current call score.
        # The app reads the danger number
        score = call["Priority Score"]

        # Higher scores go in higher group.
        # More dangerous emergencies go in the “BIG danger” basket
        if score > pivot_score:
            higher.append(call)

        # Lower scores go in lower group.
        # Less dangerous emergencies go into the smaller basket
        elif score < pivot_score:
            lower.append(call)

        # Equal scores go in equal group.
        # Because matching scores go together
        # Same-danger emergencies stay beside the leader
        else:
            equal.append(call)

    # -----------------------------------------------------
    # SAVE VISUALIZATION STEP
    # -----------------------------------------------------
    # This helps users SEE how Quicksort works.
    # -----------------------------------------------------
    # The app wants to save explanations for users
    quicksort_steps.append(
        f"""
Pivot: {pivot['Incident']} ({pivot_score})

Higher Priority Calls: {len(higher)}
Equal Priority Calls: {len(equal)}
Lower Priority Calls: {len(lower)}
"""
    )

    # -----------------------------------------------------
    # RECURSION
    # -----------------------------------------------------
    # Quicksort repeatedly calls itself.
    # -----------------------------------------------------
    # The app sorts the big basket, keeps the middle basket, then sorts the small basket
    return quicksort(higher) + equal + quicksort(lower)


# ---------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------
# Session state helps Streamlit remember information.
# ---------------------------------------------------------
# Streamlit forgets things unless state is saved
# The app checks: "Do I already remember the emergencies?"
if "calls" not in st.session_state:
    st.session_state.calls = []  # The app needs a starting empty list


# ---------------------------------------------------------
# GENERATE CALLS
# ---------------------------------------------------------
# If button is clicked, create emergency calls.
# ---------------------------------------------------------
if generate_button:

    # Clear old calls.
    st.session_state.calls = []

    # Create calls one by one.
    for i in range(number_of_calls):

        # Create a fake emergency call.
        new_call = create_random_call(i)

        # Add it to the list.
        st.session_state.calls.append(new_call)  # The app places the new emergency into memory


# ---------------------------------------------------------
# MAIN APP LOGIC
# ---------------------------------------------------------
# Only run if calls exist.
# ---------------------------------------------------------
if len(st.session_state.calls) > 0:  # The app should only work if emergencies exist

    # -----------------------------------------------------
    # START TIMER
    # -----------------------------------------------------
    # Measure how long Quicksort takes.
    # -----------------------------------------------------
    start_time = time.time()

    # Clear old Quicksort explanations.
    quicksort_steps.clear()

    # Sort the calls using Quicksort.
    sorted_calls = quicksort(st.session_state.calls)

    # Stop timer.
    end_time = time.time()

    # Calculate sorting speed.
    sorting_time = end_time - start_time

    # -----------------------------------------------------
    # ASSIGN POLICE UNITS
    # -----------------------------------------------------
    # Highest-priority calls get units first.
    # -----------------------------------------------------
    for index, call in enumerate(sorted_calls):  # The app goes through emergencies in order

        # If units are still available.
        if index < available_units:  # The app checks if any police cars are left

            # Assign police unit.
            call["Dispatch Status"] = "Assigned"

        else:

            # Otherwise the call waits.
            call["Dispatch Status"] = "Waiting"

    # -----------------------------------------------------
    # CREATE DATAFRAME
    # -----------------------------------------------------
    # DataFrames make tables and charts easier.
    # -----------------------------------------------------
    df = pd.DataFrame(sorted_calls)  # The app organizes everything into a neat spreadsheet

    # -----------------------------------------------------
    # TOP METRICS
    # -----------------------------------------------------
    st.subheader("📊 Dispatch Metrics")

    # Create 4 metric columns.
    # The app splits the screen into 4 mini windows
    metric1, metric2, metric3, metric4 = st.columns(4)

    # Total calls.
    metric1.metric(
        "Total Calls",
        len(df)  # The app counts all emergencies
    )

    # Average danger score.
    metric2.metric(
        "Average Priority",
        round(df["Priority Score"].mean(), 1)  # The app finds the "typical" / average danger score
    )

    # Assigned calls.
    metric3.metric(
        "Assigned Calls",
        (df["Dispatch Status"] == "Assigned").sum()  # The app counts how many got police help
    )

    # Sorting speed.
    metric4.metric(
        "Quicksort Time",
        f"{sorting_time:.6f}s"  # This makes the stopwatch number look pretty
    )

    # -----------------------------------------------------
    # DISPATCH QUEUE TABLE
    # -----------------------------------------------------
    st.subheader("🚨 Dispatch Queue")

    st.dataframe(df, use_container_width=True)  # Users should see all emergency data

    # -----------------------------------------------------
    # INCIDENT COUNT CHART
    # -----------------------------------------------------
    # Count how many times each incident appears.
    # -----------------------------------------------------
    # The app counts how many burglaries, assaults, and robberies happened
    incident_counts = df["Incident"].value_counts().reset_index()

    # Rename columns.
    incident_counts.columns = ["Incident", "Count"]

    # Create bar chart.
    fig_incidents = px.bar(
        incident_counts,
        x="Incident",
        y="Count",
        color="Count",
        title="Incident Type Distribution"
    )

    # Show chart.
    st.plotly_chart(fig_incidents, use_container_width=True)

    # -----------------------------------------------------
    # PRIORITY SCORE CHART
    # -----------------------------------------------------
    fig_priority = px.bar(
        df,
        x="Call ID",
        y="Priority Score",
        color="Dispatch Status",
        hover_data=["Incident", "Location"],
        title="Priority Scores by Call"
    )

    # Show chart.
    st.plotly_chart(fig_priority, use_container_width=True)

    # -----------------------------------------------------
    # QUICKSORT VISUALIZATION
    # -----------------------------------------------------
    st.subheader("🧠 Quicksort Visualization")

    st.markdown("""
Quicksort works by:
1. Choosing a pivot
2. Splitting data into groups
3. Repeating on smaller groups
""")

    # Show every Quicksort step.
    for step in quicksort_steps:

        # Expandable explanation box.
        with st.expander("View Quicksort Step"):
            st.text(step)

    # -----------------------------------------------------
    # HIGHEST PRIORITY CALL
    # -----------------------------------------------------
    # The first call is the most dangerous because
    # Quicksort sorted highest scores first.
    # -----------------------------------------------------
    top_call = sorted_calls[0]

    st.subheader("🔥 Highest Priority Emergency")

    st.warning(
        f"""
Incident: {top_call['Incident']}

Location: {top_call['Location']}

Priority Score: {top_call['Priority Score']}
"""
    )

else:

    # -----------------------------------------------------
    # STARTING MESSAGE
    # -----------------------------------------------------
    st.info(
        "Use the sidebar and click 'Generate Emergency Calls' to begin the simulation."
    )

# Run with "cd Algorithms-Quicksort/Police-Dispatch-Priority-Simulator" and then "streamlit run app.py"
