# ABOUT: A Streamlit-powered forensic investigation app that reconstructs criminal timelines by sorting evidence
# chronologically using the Merge Sort algorithm.
# Built with: Python, Streamlit, Pandas, Plotly

# =========================================================
# COLD CASE TIMELINE RECONSTRUCTOR
# =========================================================
#
# This Streamlit app helps reconstruct a criminal timeline
# using the Merge Sort algorithm.
#
# The app:
# 1. Lets the user upload a CSV file
# 2. Reads events from the CSV
# 3. Sorts the events by date/time using Merge Sort
# 4. Displays the sorted timeline
# 5. Shows a visualization
#
# =========================================================
# IMPORTS
# =========================================================

# Streamlit creates the web app interface
import streamlit as st

# Pandas helps us work with tables and CSV files
import pandas as pd

# Plotly creates interactive charts | Plotly is like a robot artist that can draw interactive pictures from data
import plotly.express as px

# Time lets us slow down animations
import time

# =========================================================
# PAGE SETTINGS
# =========================================================

# This sets the title shown in the browser tab
st.set_page_config(
    page_title="Cold Case Timeline Reconstructor",
    layout="wide"
)

# =========================================================
# TITLE SECTION
# =========================================================

# Big app title
st.title("🕵️ Cold Case Timeline Reconstructor")

# ------------------------------------------------------------
# 📘 HOW TO USE THIS APP
# ------------------------------------------------------------

st.markdown("""
## 📘 How to Use This App

### Step 1: Upload a Case File
- Use the file uploader in the sidebar
- Upload one of the provided CSV files:
  - `case_file_1.csv`
  - `case_file_2.csv`

💡 Each row in the file represents an event in the investigation.

---

### Step 2: Understand the Evidence Table
- After uploading, the app will display the **Original Evidence Data**
- Each event includes:
  - Timestamp → when the event happened
  - Event → what occurred
  - Location → where it happened
  - Suspect → who may be involved

⚠️ The events are intentionally out of order.

---

### Step 3: Reconstruct the Timeline
- Click **"🔍 Reconstruct Timeline"**
- The app will:
  - Use the **Merge Sort algorithm**
  - Sort all events by time
  - Rebuild the investigation timeline

💡 Merge Sort works by:
1. Splitting events into smaller groups
2. Sorting the small groups
3. Merging everything back together in order

---

### Step 4: Analyze the Reconstructed Timeline
- The app will display:
  - 🧩 A fully sorted timeline
  - 📈 A visual timeline chart
  - 📝 A short case summary

This helps investigators understand:
- what happened first
- what happened last
- how events connect together

---

### Step 5: Explore the Timeline Visualization
- Hover over points in the chart to see:
  - Event details
  - Locations
  - Suspects

💡 This simulates how analysts visualize criminal investigations.

---

### Step 6: Test Different Case Files
- Upload different CSV files
- Compare timelines
- Try creating your own evidence files

---

💡 How it works:
- The app converts timestamps into real datetime values
- It uses **Merge Sort** to organize events chronologically
- Earlier events appear first in the final timeline

---

💡 Try this:
- Edit one of the CSV files
- Add new fake evidence
- Change timestamps
- Re-run the reconstruction
- Watch how the timeline changes!
""")

st.divider()

# Small description under the title
st.markdown("""
Upload a case file and reconstruct the sequence of events  
using the **Merge Sort algorithm**.
""")

# =========================================================
# SIDEBAR
# =========================================================

# Streamlit has a sidebar area on the left side
st.sidebar.header("📂 Upload Case File")

# File uploader widget
# The app needs a button that lets users upload files
# The uploaded file gets stored in a variable named uploaded_file
uploaded_file = st.sidebar.file_uploader(
    "Upload a CSV file",
    type=["csv"]  # the app only wants CSV files
)

# =========================================================
# MERGE SORT SECTION
# =========================================================

# Merge Sort is a "divide and conquer" algorithm.
#
# It works like this:
#
# STEP 1:
# Split a list into smaller pieces
#
# STEP 2:
# Keep splitting until each piece has 1 item
#
# STEP 3:
# Merge everything back together in sorted order
#
# =========================================================

def merge(left, right):
    """
    This function combines TWO sorted lists
    into ONE sorted list.
    """

    # This empty list will store the final result
    result = []

    # i is a pointer that tracks position in LEFT list
    i = 0

    # j is a pointer that tracks position in RIGHT list
    j = 0

    # Keep looping while BOTH lists still have items
    # The app wants to keep comparing items until one list runs out
    while i < len(left) and j < len(right):

        # Compare timestamps
        # The app compares timestamps to see which event happened earlier
        if left[i]["datetime"] <= right[j]["datetime"]:

            # Add LEFT item to result
            # The earlier event should go into the final sorted list
            result.append(left[i])

            # Move LEFT pointer forward
            # After using one item, the app moves to the next item in the left list
            i += 1

        else:  # If the left event is NOT earlier, then the right event must be earlier
            # Add RIGHT item to result
            # The earlier right-side event gets added to the sorted result
            result.append(right[j])

            # Move RIGHT pointer forward
            # The app moves to the next item in the right list
            j += 1

    # =====================================================
    # Sometimes one list still has leftover items
    # after the comparisons are done.
    #
    # We add the remaining items here.
    # =====================================================

    # Add remaining LEFT items
    while i < len(left):  # While pointer i still hasn't reached the end of left list
        result.append(left[i])  # Leftover items still belong in the final result
        i += 1  # The app keeps moving through the remaining left items

    # Add remaining RIGHT items
    while j < len(right):  # While pointer j still hasn't reached the end of right list
        result.append(right[j])  # Remaining right-side items still need to be added
        j += 1  # The app keeps moving through the right list

    # Return the finished sorted list
    return result

# =========================================================

def merge_sort(events):  # The brain of the sorting system
    """
    Recursive Merge Sort function.
    """

    # BASE CASE:
    # If list has 0 or 1 item,
    # it is already sorted.
    if len(events) <= 1:
        return events

    # Find middle position because Merge Sort splits lists into halves
    middle = len(events) // 2

    # Split list into LEFT half [index 0 => middle point]
    left_half = events[:middle]

    # Split list into RIGHT half [middle point => end]
    right_half = events[middle:]

    # Recursively sort LEFT side
    left_sorted = merge_sort(left_half)

    # Recursively sort RIGHT side
    right_sorted = merge_sort(right_half)

    # Merge both sorted halves together
    # After both halves are sorted, they must be merged together into one sorted list.
    return merge(left_sorted, right_sorted)

# =========================================================
# MAIN APP LOGIC
# =========================================================

# Only run this code if a file was uploaded
if uploaded_file is not None:

    # =====================================================
    # READ CSV FILE
    # =====================================================

    # Read uploaded CSV into a dataframe
    df = pd.read_csv(uploaded_file)

    # Show raw data
    st.subheader("📄 Original Evidence Data")

    st.dataframe(df)  # The app displays the CSV data as a table on the webpage

    # =====================================================
    # DATE CONVERSION
    # =====================================================

    # Convert "timestamp" column into real datetime objects
    #
    # This allows Python to compare dates correctly.
    #
    # Example:
    # "2025-01-01 12:30"
    #
    # becomes a datetime object.
    #
    df["datetime"] = pd.to_datetime(df["timestamp"])

    # =====================================================
    # CONVERT DATAFRAME INTO LIST OF DICTIONARIES
    # =====================================================

    # Merge Sort works better with lists
    #
    # So we convert dataframe rows into dictionaries.
    #
    events = df.to_dict("records")

    # =====================================================
    # SORT BUTTON
    # =====================================================

    if st.button("🔍 Reconstruct Timeline"):

        # Show loading spinner
        with st.spinner("Sorting evidence using Merge Sort..."):

            # Small pause for dramatic effect
            time.sleep(1)

            # Run Merge Sort
            sorted_events = merge_sort(events)

        # =================================================
        # CONVERT SORTED RESULTS BACK INTO DATAFRAME
        # =================================================

        sorted_df = pd.DataFrame(sorted_events)

        # =================================================
        # SHOW SORTED TIMELINE
        # =================================================

        st.subheader("🧩 Reconstructed Timeline")

        st.dataframe(
            #  The app wants only certain columns from the table.
            #  These are the important columns users should see.
            sorted_df[
                [
                    "timestamp",
                    "event",
                    "location",
                    "suspect"
                ]
            ]
        )

        # =================================================
        # TIMELINE VISUALIZATION
        # =================================================

        st.subheader("📈 Timeline Visualization")

        # Create event numbers
        # The graph needs numbers for the vertical axis
        sorted_df["event_number"] = range(1, len(sorted_df) + 1)

        # Create scatter plot
        fig = px.scatter(  # The app starts building a scatter plot graph
            sorted_df,  # The chart needs data to draw from
            x="datetime",  # Time should appear on the horizontal axis
            y="event_number",  # Event order should appear vertically
            hover_data=[  # The app wants extra information to appear when users hover over points
                # These are the details users should see while hovering
                "event",
                "location",
                "suspect"
            ],
            title="Cold Case Event Timeline"
        )

        # Make points larger
        # The app wants larger graph dots so users can see them easily
        fig.update_traces(marker=dict(size=14))

        # Show chart
        # The app displays the graph on the webpage
        st.plotly_chart(fig, use_container_width=True)

        # =================================================
        # CASE SUMMARY
        # =================================================

        st.subheader("📝 Case Summary")

        # Earliest event
        first_event = sorted_df.iloc[0]

        # Latest event
        last_event = sorted_df.iloc[-1]

        st.write(
            f"""
            The reconstructed timeline begins on
            **{first_event['timestamp']}**
            and ends on
            **{last_event['timestamp']}**.
            """
        )

        st.write(
            f"""
            Total events analyzed:
            **{len(sorted_df)}**
            """
        )

# =========================================================
# IF NO FILE IS UPLOADED
# =========================================================

else:

    st.info("Upload a CSV file to begin.")

    # =====================================================
    # SAMPLE CSV FORMAT
    # =====================================================

    st.subheader("📋 Expected CSV Format")

    sample_df = pd.DataFrame({
        "timestamp": [
            "2025-01-01 21:15",
            "2025-01-01 22:40"
        ],
        "event": [
            "Witness heard shouting",
            "Security camera offline"
        ],
        "location": [
            "Apartment Alley",
            "Downtown Bank"
        ],
        "suspect": [
            "Unknown",
            "Marcus Reed"
        ]
    })

    st.dataframe(sample_df)

st.markdown("---")


# Run with "cd Algorithms-Merge-Sort/Cold-Case-Timeline-Reconstructor" and then "streamlit run app.py"
