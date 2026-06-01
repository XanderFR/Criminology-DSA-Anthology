# ABOUT: A Streamlit-based cybersecurity incident management simulator that uses a priority queue to automatically
# process and resolve the most critical security incidents first.
# Built with: Python, Streamlit

# --------------------------------------------------
# 💻 CYBERCRIME RESPONSE QUEUE (PRIORITY QUEUE)
# --------------------------------------------------
# This app tells a simple story:
#
# "We are a cyber security team.
# Problems (incidents) come in.
# We cannot fix everything at once.
# So we fix the MOST IMPORTANT problem first."
#
# We use a PRIORITY QUEUE to decide what comes first.
# --------------------------------------------------


# 🎨 We import Streamlit to build our app interface
import streamlit as st

# 🧠 We import heapq to create a priority queue
# (a smart list that always gives us the most important item first)
import heapq

# 🔢 This helps us keep track of order (who came first)
import itertools  # We need a machine that counts forever


# --------------------------------------------------
# 📦 SESSION STATE (THIS IS OUR MEMORY)
# --------------------------------------------------
# Streamlit refreshes the page often,
# so we store important data here so it is not lost.

if "incident_queue" not in st.session_state:  # Do we already have a queue saved?”
    # This is our priority queue (starts empty)
    st.session_state.incident_queue = []  # If not, we create one

if "resolved_incidents" not in st.session_state:  # We also need memory for incidents we already fixed | This checks if
    # that memory exists yet
    # This stores incidents we already fixed
    st.session_state.resolved_incidents = []

if "incident_input" not in st.session_state:  # We need to remember what the user typed
    # This stores what the user types in the input box
    st.session_state.incident_input = ""


def load_dummy_incidents():
    # Clear existing data for clean demo
    st.session_state.incident_queue = []
    st.session_state.resolved_incidents = []

    # We reuse the same counter pattern safely
    global counter
    counter = itertools.count()

    # =========================
    # 🔥 CRITICAL INCIDENTS
    # =========================
    heapq.heappush(st.session_state.incident_queue,
                   (1, next(counter), "Corporate database breach detected (SQL injection attack)")
                   )

    heapq.heappush(st.session_state.incident_queue,
                   (1, next(counter), "Ransomware encrypting hospital systems"))

    # =========================
    # ⚠️ HIGH PRIORITY
    # =========================
    heapq.heappush(st.session_state.incident_queue,
                   (2, next(counter), "Malware spreading across internal network"))

    heapq.heappush(st.session_state.incident_queue,
                   (2, next(counter), "Suspicious admin login from unknown IP"))

    # =========================
    # 🟡 MEDIUM PRIORITY
    # =========================
    heapq.heappush(st.session_state.incident_queue,
                   (3, next(counter), "Unusual outbound traffic spike"))

    heapq.heappush(st.session_state.incident_queue,
                   (3, next(counter), "Phishing email campaign reported by users"))

    # =========================
    # 🟢 LOW PRIORITY
    # =========================
    heapq.heappush(st.session_state.incident_queue,
                   (4, next(counter), "Blocked spam email attempt"))

    heapq.heappush(st.session_state.incident_queue,
                   (4, next(counter), "Password reset abuse attempt (non-critical)"))

# --------------------------------------------------
# 🔢 COUNTER (TO KEEP ORDER FAIR)
# --------------------------------------------------
# If two incidents have the same priority,
# we use this counter so the earlier one is handled first.
counter = itertools.count()  # We need ticket numbers


# --------------------------------------------------
# 🛠️ FUNCTION: ADD INCIDENT
# --------------------------------------------------
# This runs when the "Add Incident" button is clicked

def add_incident():

    # Get what the user typed
    text = st.session_state.incident_input

    # Check if the input is not empty
    if text.strip() != "":

        # Get the priority number (1, 2, 3, or 4)
        # Because the dropdown stores TWO things:
        # EXAMPLE: (1, "🔥 Critical")
        # This line grabs only the first part: 1
        # We need the number because the queue sorts using numbers
        priority_value = st.session_state.selected_priority[0]

        # Get a unique number (like a ticket number)
        count = next(counter)

        # Add the incident to the priority queue
        # The queue sorts by:
        # 1. priority (importance)
        # 2. count (who came first)
        heapq.heappush(
            st.session_state.incident_queue,
            (priority_value, count, text)
        )  # Smaller priority numbers come first.

        # Clear the input box (so user doesn't have to erase it)
        st.session_state.incident_input = ""

        st.success("Incident added to the queue!")

    else:
        # If nothing was typed, show a warning
        st.warning("Please describe the incident!")


# --------------------------------------------------
# 🛠️ FUNCTION: RESOLVE INCIDENT
# --------------------------------------------------
# This removes the MOST IMPORTANT incident

def resolve_incident():

    # Check if queue has something | Empty list = False | Non-empty list = True
    if st.session_state.incident_queue:

        # Remove the highest priority item
        # heappop() always removes the smallest priority number first
        resolved = heapq.heappop(st.session_state.incident_queue)

        # Save it in resolved list
        st.session_state.resolved_incidents.append(resolved)

        st.success(f"Resolved: {resolved[2]}")

    else:
        st.warning("No incidents to resolve!")


# --------------------------------------------------
# 🎨 APP TITLE + INTRO
# --------------------------------------------------

st.set_page_config(
    page_title="Cybercrime Response Queue Simulator"
)

st.title("💻 Cybercrime Response Queue Simulator")

# --------------------------------------------------
# 📘 HOW TO USE THIS APP
# --------------------------------------------------

st.markdown("""
## 📘 How to Use This App

This app simulates how a cyber security team handles incoming incidents using a **priority queue**.

---

### Step 1: Report a New Incident
- Type what happened in the input box  
  (example: "Data breach", "Phishing email")
- Choose how serious it is:
  - 🔥 Critical = most urgent
  - ⚠️ High = very important
  - 🟡 Medium = moderate
  - 🟢 Low = minor issue
- Click **"Add Incident"**

---

### Step 2: View the Queue
- Go to **Current Incident Queue**
- Incidents are automatically sorted by priority:
  - Lower number = higher priority
  - Priority 1 will always be handled first

---

### Step 3: Resolve Incidents
- Click **"Resolve Next Incident"**
- The system will:
  - Remove the MOST important incident
  - Move it to the resolved list

💡 Even if an incident was added later, it can be resolved first if it has higher priority!

---

### Step 4: Check Resolved Incidents
- Look at **Resolved Incidents**
- This shows everything your team has already fixed

---

### Step 5: Watch the Stats
- See how many incidents are:
  - Waiting
  - Resolved

---

💡 How it works:
- The app uses a **priority queue**
- The most important task always comes out first
- If two incidents have the same priority:
  - The one added earlier is handled first

---

💡 Try this:
- Add a low priority incident
- Then add a critical one
- Resolve → notice the critical one gets fixed first!
""")

st.divider()

st.write(
    "We are a cyber security team. Incidents come in, and we fix the most serious ones first!"
)

st.header("🧪 Demo Data")

if st.button("Load Dummy Cyber Incidents"):
    load_dummy_incidents()
    st.success("Dummy incident queue loaded!")

# --------------------------------------------------
# 📝 INPUT SECTION
# --------------------------------------------------
st.header("🚨 Report a New Incident")

# Text input (connected to session state)
st.text_input(
    "What happened? (example: Data breach)",
    key="incident_input"
)

# Priority selection
# Lower number = more important
priority_options = [
    (1, "🔥 Critical (data breach, system hacked)"),
    (2, "⚠️ High (malware, ransomware)"),
    (3, "🟡 Medium (suspicious activity)"),
    (4, "🟢 Low (phishing email)")
]

selected = st.selectbox(
    "How serious is it?",
    options=priority_options,
    format_func=lambda x: x[1]  # x[1] grabs the emoji + text part of the priority options tuples from priority_options
)

# Store selected priority in session state
st.session_state.selected_priority = selected

# Button that triggers add_incident()
st.button("Add Incident", on_click=add_incident)


# --------------------------------------------------
# 📋 SHOW CURRENT QUEUE
# --------------------------------------------------
st.header("📋 Current Incident Queue")

if not st.session_state.incident_queue:  # We check if the queue is empty | not flips True/False
    st.info("No incidents waiting. Great job team! 🎉")

else:
    # Sort queue for display (so it's easier to read)
    sorted_queue = sorted(st.session_state.incident_queue)

    for item in sorted_queue:
        priority_value, count, name = item
        st.write(f"Priority {priority_value} → {name}")


# --------------------------------------------------
# 🛠️ RESOLVE INCIDENT BUTTON
# --------------------------------------------------
st.header("🛠️ Fix the Next Incident")

st.button("Resolve Next Incident", on_click=resolve_incident)


# --------------------------------------------------
# ✅ SHOW RESOLVED INCIDENTS
# --------------------------------------------------
st.header("✅ Resolved Incidents")

if not st.session_state.resolved_incidents:  # We check if anything has been resolved yet
    st.info("Nothing resolved yet.")

else:
    for item in st.session_state.resolved_incidents:  # We want to display every resolved incident
        priority_value, count, name = item  # We unpack the tuple again into readable variables
        st.write(f"✔️ {name} (Priority {priority_value})")


# --------------------------------------------------
# 📊 SIMPLE STATS
# --------------------------------------------------
st.header("📊 Stats")

st.write(f"Incidents waiting: {len(st.session_state.incident_queue)}")
st.write(f"Incidents resolved: {len(st.session_state.resolved_incidents)}")

# Run with "cd Data-Structures-Queue/Cybercrime-Response-Queue-Simulator" and then "streamlit run app.py"
