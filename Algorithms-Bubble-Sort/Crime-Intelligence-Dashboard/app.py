# ABOUT: A data-driven educational dashboard that demonstrates bubble sort, weighted risk scoring, and interactive crime
# intelligence analysis using Python and Streamlit.
# Built with: Python, Streamlit, Pandas

# =========================
# IMPORTS
# =========================

# Streamlit is what turns this Python file into a web app
import streamlit as st

# Pandas is used for handling tables (like CSV files)
import pandas as pd

# Time lets us slow down animations so humans can see changes
import time

# StringIO lets us treat text like a file (so we can embed CSVs) | pandas gets a fake paper document made from a string
from io import StringIO


# =========================
# STREAMLIT PAGE SETUP
# =========================

# Set browser tab title and layout style
st.set_page_config(
    page_title="Crime Intelligence Dashboard",
    layout="wide"  # Wide layout gives tables and tabs more room to breathe
)

# Big title at the top of the page
st.title("Crime Intelligence Dashboard")


# =========================
# 📘 HOW TO USE THIS APP
# =========================

st.markdown("""
# 📘 How to Use This App

This dashboard has 3 tabs. Follow these steps:

---

## 🟢 Tab 1: Crime Severity
1. Look at the crime data table
2. Adjust the sliders in the sidebar:
   - Severity Weight → how serious the crime is
   - Frequency Weight → how often it happens
   - Economic Impact → financial damage
   - Violence Bonus → extra points for violent crimes
3. Click **"Run Crime Bubble Sort"**
4. Watch how the table changes step-by-step
   - The app compares and swaps rows to rank crimes

---

## 🔵 Tab 2: Recidivism (Reoffending Risk)
1. Look at the offender data table
2. Adjust the sidebar sliders:
   - Prior Offenses → more past crimes = higher risk
   - Years Since → more time = lower risk
   - Youth Bonus → younger offenders get extra risk
3. Click **"Run Recidivism Bubble Sort"**
4. Watch how offenders are sorted by risk

---

## 🟣 Tab 3: Risk Intersection
1. This tab shows a quick preview of:
   - Top crimes
   - Top offenders
2. No buttons needed here — just observe the data

---

💡 What is Bubble Sort?
- It compares two items at a time
- If they are in the wrong order, it swaps them
- It repeats until everything is sorted

💡 Tip:
- Try changing the sliders and running the sort again
- You will see different rankings each time
""")

st.divider()


# =========================
# EMBEDDED DATA (CSV FILES)
# =========================

# Instead of reading external files, we store them as text inside Python

# The app needs crime data to work with
CRIMES_CSV = """type,severity,frequency,economic_impact,violent
Robbery,8,50,20000,True
Fraud,6,70,50000,False
Assault,9,40,15000,True
Burglary,7,60,10000,False
Homicide,10,5,100000,True
Cybercrime,7,85,75000,False
Arson,8,12,40000,True
Drug Trafficking,9,30,90000,True
Vandalism,4,95,5000,False
Kidnapping,10,3,120000,True
"""

# The app also needs offender data for the recidivism section
OFFENDERS_CSV = """name,prior_offenses,years_since,age
A,5,1,22
B,2,5,35
C,8,0,19
D,3,2,28
E,6,1,24
F,1,7,42
G,10,0,21
H,4,3,31
I,7,2,26
J,9,1,20
"""


# =========================
# SCORING FUNCTIONS
# =========================

# This function calculates how serious a crime is
# It combines multiple factors into ONE score
def crime_score(crime, weights):  # The app needs a reusable recipe for calculating how serious a crime is

    # We start with a score of zero and build it up based on various number values, including slider settings
    score = (
        crime["severity"] * weights["severity"] +
        crime["frequency"] * weights["frequency"] +
        crime["economic_impact"] * weights["economic"]
    )

    # If the crime is violent, we add extra points
    # This makes violent crimes rank higher
    if crime["violent"]:
        score += weights["violence_bonus"]

    return score


# This function calculates how likely someone is to reoffend
# This is called "risk scoring"
def risk_score(offender, weights):

    # Start with a base score
    # More past crimes = higher risk
    # More time since last crime = lower risk
    score = (
        offender["prior_offenses"] * weights["offenses"]
        - offender["years_since"] * weights["time"]
    )

    # Younger offenders (<25) get a small extra risk boost
    if offender["age"] < 25:
        score += weights["youth_bonus"]

    return score


# =========================
# BUBBLE SORT (STEP-BY-STEP)
# =========================

# This function sorts a list using bubble sort
# BUT instead of doing it instantly, it shows each step
# This is useful for animations in Streamlit
def bubble_sort_steps(items, key_func):  # items = the list being sorted | key_func = the scoring rule

    # Make a copy so we don't destroy original data
    arr = items.copy()

    # Get the number of items
    n = len(arr)

    # Outer loop: how many passes we make through the list
    # Bubble sort needs multiple passes through the list
    # This outer loop repeats the whole process
    for i in range(n):

        # Inner loop: compare neighbors | n - i - 1 is the rightmost index of the array, shifts left during sorting
        for j in range(0, n - i - 1):

            # Show current state BEFORE comparison
            # The app wants to show the current sorting step before comparing items
            # yield pauses the function and sends information out little by little
            yield arr.copy(), j, j + 1, "compare"

            # Compare two items using their score
            # key_func decides how "big" each item is
            # If the left item has a smaller score than the right item
            if key_func(arr[j]) < key_func(arr[j + 1]):

                # Swap if left is smaller than right
                # We want higher scores first
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

                # Show state AFTER swapping
                # The app wants to show the updated list after the swap
                yield arr.copy(), j, j + 1, "swap"

    # When everything is done, output final sorted list
    # Because the app announces: "Sorting is finished!"
    yield arr.copy(), None, None, "done"


# =========================
# TABS
# =========================

# Create 3 tabs for different views
tab1, tab2, tab3 = st.tabs([
    "Crime Severity",
    "Recidivism",
    "Risk Intersection"
])


# =========================
# TAB 1: CRIME SEVERITY
# =========================

with tab1:

    st.header("Crime Severity Ranking")

    # Convert CSV text into a DataFrame (table)
    # pandas needs to turn the CSV text into a real table
    crimes_df = pd.read_csv(StringIO(CRIMES_CSV))

    # Convert table into list of dictionaries
    # This makes it easier to sort manually
    crimes = crimes_df.to_dict("records")

    # Sidebar controls (sliders)
    st.sidebar.header("Crime Weights")

    # Each slider controls how important a factor is
    severity_w = st.sidebar.slider("Severity Weight", 0.0, 5.0, 2.0)
    freq_w = st.sidebar.slider("Frequency Weight", 0.0, 5.0, 0.5)
    econ_w = st.sidebar.slider("Economic Impact Weight", 0.0, 5.0, 0.3)
    violence_bonus = st.sidebar.slider("Violence Bonus", 0.0, 20.0, 10.0)

    # Store all weights in one dictionary
    weights = {
        "severity": severity_w,
        "frequency": freq_w,
        "economic": econ_w,
        "violence_bonus": violence_bonus
    }

    # Show raw data table
    st.subheader("Raw Data")
    st.dataframe(crimes_df)

    # Button to start sorting animation
    if st.button("Run Crime Bubble Sort"):

        # Create a placeholder we can update repeatedly
        # The app needs an empty space it can keep updating
        placeholder = st.empty()

        # Run step-by-step bubble sort
        # The app starts receiving sorting steps one-by-one
        for state, i, j, action in bubble_sort_steps(
            crimes,
            key_func=lambda x: crime_score(x, weights)  # Bubble sort needs to know HOW to score each crime
        ):

            # Convert current state into table
            # The current sorting state must become a table again for display
            df = pd.DataFrame(state)

            # Update display (creates animation effect)
            # The app updates the table display repeatedly
            placeholder.dataframe(df)

            # If a swap happened, explain it
            # The app checks whether a swap just happened
            if action == "swap":
                st.write(f"Swapped positions {i} and {j}")

            # Slow down so humans can see changes
            # The app pauses for 0.2 seconds so humans can see the animation
            time.sleep(0.2)


# =========================
# TAB 2: RECIDIVISM
# =========================

with tab2:

    st.header("Recidivism Analysis")

    # Load offender data
    offenders_df = pd.read_csv(StringIO(OFFENDERS_CSV))

    # Convert to list for sorting
    offenders = offenders_df.to_dict("records")

    # Sidebar controls
    st.sidebar.header("Recidivism Weights")

    offense_w = st.sidebar.slider("Prior Offenses Weight", 0.0, 5.0, 2.0)
    time_w = st.sidebar.slider("Years Since Weight", 0.0, 5.0, 1.5)
    youth_bonus = st.sidebar.slider("Youth Bonus (<25)", 0.0, 10.0, 5.0)

    # Store weights
    weights = {
        "offenses": offense_w,
        "time": time_w,
        "youth_bonus": youth_bonus
    }

    # Show table
    st.subheader("Offender Data")
    st.dataframe(offenders_df)

    # Start sorting animation
    if st.button("Run Recidivism Bubble Sort"):

        placeholder = st.empty()

        for state, i, j, action in bubble_sort_steps(
            offenders,
            key_func=lambda x: risk_score(x, weights)
        ):

            df = pd.DataFrame(state)
            placeholder.dataframe(df)

            if action == "swap":
                st.write(f"Swapped {i} and {j}")

            time.sleep(0.2)


# =========================
# TAB 3: RISK INTERSECTION
# =========================

with tab3:

    st.header("Risk Intersection")

    # Simple explanation of what this section shows
    st.write("This section compares top crimes and offenders side-by-side.")

    # Reload data again for display
    crimes_df = pd.read_csv(StringIO(CRIMES_CSV))
    offenders_df = pd.read_csv(StringIO(OFFENDERS_CSV))

    # Show top crimes (just preview, not sorted)
    st.subheader("Top Crimes (Preview)")
    st.dataframe(crimes_df.head(3))

    # Show top offenders (just preview)
    st.subheader("Top Offenders (Preview)")
    st.dataframe(offenders_df.head(3))


# =========================
# FOOTER
# =========================

st.markdown("---")

# Small disclaimer at the bottom
st.caption("Educational demo only — not a real risk assessment tool.")

# Run with "cd Algorithms-Bubble-Sort/Crime-Intelligence-Dashboard" and then "streamlit run app.py"