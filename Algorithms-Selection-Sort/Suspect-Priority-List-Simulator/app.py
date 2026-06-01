# ABOUT: An interactive simulator that teaches selection sort by showing how investigators rank suspects
# step-by-step using customizable suspicion scores.
# Built with: Python, Streamlit, Pandas

import streamlit as st
import pandas as pd

# ============================================================
# 🧠 SUSPECT PRIORITY SIMULATOR
# This app simulates how investigators might rank suspects
# based on different "risk factors" using selection sort.
# ============================================================

# ------------------------------------------------------------
# 🧮 STEP 1: Calculate a "suspicion score"
# ------------------------------------------------------------
# Each suspect has different traits (motive, opportunity, etc.)
# We combine them into one number called a "score".
# Higher score = more suspicious

def suspicion_score(suspect, weights):
    return (
        suspect["motive"] * weights["motive"] +  # Motive should increase suspicion depending on how important motive is
        suspect["opportunity"] * weights["opportunity"] +  # Having the chance to commit the crime also matters
        suspect["record"] * weights["record"] -  # Past criminal history increases suspicion
        suspect["alibi"] * weights["alibi"]  # strong alibi lowers suspicion
    )

# ------------------------------------------------------------
# 🧪 STEP 2: Default suspects (our starter "case file")
# ------------------------------------------------------------
# This saves you from typing data every time the app runs.

DEFAULT_SUSPECTS = [
    {
        "name": "Alex Mercer",
        "motive": 8,
        "opportunity": 7,
        "record": 5,
        "alibi": 3,
    },
    {
        "name": "Jamie Chen",
        "motive": 5,
        "opportunity": 6,
        "record": 2,
        "alibi": 8,
    },
    {
        "name": "Sam Rivera",
        "motive": 6,
        "opportunity": 9,
        "record": 7,
        "alibi": 4,
    },
    {
        "name": "Taylor Brooks",
        "motive": 4,
        "opportunity": 3,
        "record": 1,
        "alibi": 9,
    },
    {
        "name": "Jordan Lee",
        "motive": 7,
        "opportunity": 5,
        "record": 6,
        "alibi": 2,
    },
]

# ------------------------------------------------------------
# 🔄 STEP 3: Selection Sort (investigation ordering system)
# ------------------------------------------------------------
# This is the algorithm part!
# It works like this:
# 1. Find the most suspicious person
# 2. Put them at the top
# 3. Repeat for the rest

def selection_sort_steps(suspects, weights):
    steps = []  # we store each step so we can show it later
    arr = suspects.copy()  # We don’t want to damage the original suspect list | We make a photocopy before sorting

    n = len(arr)  # The algorithm needs to know how many suspects there are

    for i in range(n):  # Selection sort checks each position one by one
        max_index = i  # We temporarily assume the current suspect is the most suspicious

        # Find the most suspicious remaining suspect
        for j in range(i + 1, n):  # The algorithm compares the current suspect with everyone after them
            # We compare suspicion scores
            if suspicion_score(arr[j], weights) > suspicion_score(arr[max_index], weights):
                max_index = j  # We found a more suspicious suspect

        # Swap them into the "top priority" position
        arr[i], arr[max_index] = arr[max_index], arr[i]

        # Save what happened in this step
        steps.append({
            "step": i + 1,  # We label which step number this is
            "chosen": arr[i]["name"],  # We save which suspect became top priority
            "state": arr.copy()  # We save the current order of suspects
        })

    return steps  # The function needs to give back all saved steps

# ------------------------------------------------------------
# 🖥️ STEP 4: Streamlit UI (what you see in the browser)
# ------------------------------------------------------------
st.set_page_config(
    page_title="Suspect Priority List Simulator"
)

st.title("🕵️ Suspect Priority List Simulator")

# ------------------------------------------------------------
# 📘 HOW TO USE THIS APP
# ------------------------------------------------------------

st.markdown("""
## 📘 How to Use This App

### Step 1: Understand the Case File
- Look at the **Current Case File** table
- Each suspect has:
  - Motive → reason to commit the crime
  - Opportunity → chance to commit it
  - Record → past criminal history
  - Alibi → proof they were somewhere else

---

### Step 2: Adjust Investigation Settings
- Use the sliders in the sidebar to control importance:
  - Motive → how much motive matters
  - Opportunity → how much access matters
  - Criminal Record → past behavior importance
  - Alibi → reduces suspicion (higher = stronger defense)

💡 Changing these will change who looks most suspicious!

---

### Step 3: Run the Investigation
- Click **"▶ Run Investigation"**
- The app will:
  - Rank suspects using a sorting algorithm
  - Show each step of the process
  - Move the most suspicious person to the top each time

---

### Step 4: Watch the Steps
- Each step shows:
  - 👀 Who the investigator focuses on
  - 📊 A table of suspects
  - A **score** showing how suspicious each person is

---

### Step 5: Reset if Needed
- Click **"🧪 Reset to Default Case"** to start over

---

💡 How it works:
- The app calculates a **suspicion score** for each suspect
- Higher score = more suspicious
- It uses **Selection Sort** to rank suspects step-by-step

---

💡 Try this:
- Change the slider values
- Run the investigation again
- See how the top suspect changes!
""")

st.divider()

st.write("""
This app simulates how an investigator might rank suspects
based on different traits using a sorting algorithm.
""")

# ------------------------------------------------------------
# ⚖️ STEP 5: Sliders (controls for "importance" of traits)
# ------------------------------------------------------------
# These let you change how important each factor is.

st.sidebar.header("⚖️ Investigation Settings")

weights = {  # We store all slider values together
    "motive": st.sidebar.slider("Motive importance", 0.0, 1.0, 0.3),
    "opportunity": st.sidebar.slider("Opportunity importance", 0.0, 1.0, 0.3),
    "record": st.sidebar.slider("Criminal record importance", 0.0, 1.0, 0.25),
    "alibi": st.sidebar.slider("Alibi strength (reduces suspicion)", 0.0, 1.0, 0.15),
}

# ------------------------------------------------------------
# 🧠 STEP 6: Store suspects in memory (so app remembers them)
# ------------------------------------------------------------
# Streamlit reruns code often, so we use session_state
# to keep data between interactions.

if "suspects" not in st.session_state:  # The app checks if suspects are already saved in memory
    st.session_state.suspects = DEFAULT_SUSPECTS

# ------------------------------------------------------------
# 🎲 Buttons (user actions)
# ------------------------------------------------------------

col1, col2 = st.columns(2)  # We want two side-by-side button areas

with col1:
    if st.button("🧪 Reset to Default Case"):
        st.session_state.suspects = DEFAULT_SUSPECTS  # Pressing reset should restore original suspects

with col2:
    run = st.button("▶ Run Investigation")

# ------------------------------------------------------------
# 📂 STEP 7: Show current suspects
# ------------------------------------------------------------

st.subheader("📂 Current Case File")

df = pd.DataFrame(st.session_state.suspects)

st.dataframe(df)

# ------------------------------------------------------------
# 🔍 STEP 8: Run the investigation (sorting process)
# ------------------------------------------------------------

if run:
    st.subheader("🔍 Investigation Steps (Selection Sort in action)")

    steps = selection_sort_steps(st.session_state.suspects, weights)

    # Show each step one by one
    for step in steps:
        st.markdown(f"### Step {step['step']}")
        st.write(f"👀 Investigator focuses on: **{step['chosen']}**")

        # Convert current state into a table | We convert the saved suspect order into a table
        step_df = pd.DataFrame(step["state"])

        # Add computed suspicion scores for display
        step_df["score"] = step_df.apply(  # We want to add suspicion scores to the table
            lambda s: suspicion_score(s, weights),  # Each suspect needs their score calculated
            axis=1
        )

        st.dataframe(step_df)

        st.write("---")

# Run with "cd Algorithms-Selection-Sort/Suspect-Priority-List-Simulator" and then "streamlit run app.py"