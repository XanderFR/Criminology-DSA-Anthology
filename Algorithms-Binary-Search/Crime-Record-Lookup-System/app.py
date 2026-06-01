# ABOUT: An interactive Python Streamlit application that visualizes how Binary Search efficiently searches a sorted
# crime record database step by step.
# Built with: Python, Streamlit

import streamlit as st
import time  # To help us measure the amount of time needed to run the binary search

# ============================================================
# 🕵️ CRIME RECORD LOOKUP SYSTEM (STREAMLIT VERSION)
# Uses Binary Search to find a record quickly
# ============================================================

# ------------------------------------------------------------
# 🖥️ STREAMLIT UI
# ------------------------------------------------------------

# This sets the title shown in the browser tab
st.set_page_config(
    page_title="Crime Record Lookup System"
)
st.title("🕵️ Crime Record Lookup System")
st.write("This app uses **Binary Search** to find crime records quickly.")

# ------------------------------------------------------------
# 📘 HOW TO USE THIS APP (MOVED UNDER TITLE)
# ------------------------------------------------------------

st.markdown("""
### 📘 How to Use This App

Follow these simple steps:

1. **Look at the valid ID range**
   - The app shows you the smallest and largest Record ID you can search

2. **Enter a Record ID**
   - Type a number inside the allowed range into the input box

3. **Click "Search Record"**
   - The app will start searching using Binary Search

4. **Watch how the search works**
   - The app will show each step:
     - Which record it checks
     - How the search range changes

5. **See the final result**
   - If found → you will see the person's name and crime
   - If not found → you will see an error message

💡 Think of Binary Search like guessing a number:
- It always checks the middle first
- Then eliminates half of the remaining options each time
""")

st.divider()  # This draws a horizontal line on the screen

# ------------------------------------------------------------
# 📂 1. Fake crime database (must be sorted!)
# ------------------------------------------------------------

records = [{"record_id": 1001, "name": "John Doe", "crime": "Burglary"},
           {"record_id": 1002, "name": "Jane Smith", "crime": "Fraud"},
           {"record_id": 1003, "name": "Alex Lee", "crime": "Theft"},
           {"record_id": 1004, "name": "Maria Garcia", "crime": "Arson"},
           {"record_id": 1005, "name": "David Kim", "crime": "Cybercrime"},
           {"record_id": 1006, "name": "Sarah Johnson", "crime": "Robbery"},
           {"record_id": 1007, "name": "Michael Brown", "crime": "Assault"},
           {"record_id": 1008, "name": "Emily Davis", "crime": "Forgery"},
           {"record_id": 1009, "name": "Chris Wilson", "crime": "Fraud"},
           {"record_id": 1010, "name": "Laura Martinez", "crime": "Vandalism"},
           {"record_id": 1011, "name": "Robert Taylor", "crime": "Pickpocketing"},
           {"record_id": 1012, "name": "Olivia Anderson", "crime": "Shoplifting"},
           {"record_id": 1013, "name": "William Thomas", "crime": "Burglary"},
           {"record_id": 1014, "name": "Sophia Moore", "crime": "Fraud"},
           {"record_id": 1015, "name": "James Jackson", "crime": "Arson"},
           {"record_id": 1016, "name": "Isabella White", "crime": "Cybercrime"},
           {"record_id": 1017, "name": "Benjamin Harris", "crime": "Robbery"},
           {"record_id": 1018, "name": "Mia Martin", "crime": "Forgery"},
           {"record_id": 1019, "name": "Daniel Thompson", "crime": "Assault"},
           {"record_id": 1020, "name": "Ava Garcia", "crime": "Vandalism"}, ]

# ------------------------------------------------------------
# 📌 Show valid ID range
# ------------------------------------------------------------

def show_range(records):  # Returns the numbers for the smallest ID and then the largest ID
    return records[0]["record_id"], records[-1]["record_id"]

# ------------------------------------------------------------
# 🔍 Binary Search (step-by-step version for Streamlit)
# ------------------------------------------------------------

def binary_search_steps(records, target_id):
    left = 0  # Search starts at index 0, the leftmost side of the search area
    right = len(records) - 1  # The rightmost side of the search area

    steps = []  # An empty list to save every search step, later the app shows these steps to the user

    start_time = time.time()  # Starts the stopwatch

    while left <= right:  # Keep searching while there is still space to search
        #  If left passes right: there’s nowhere left to look or the item does not exist

        mid = (left + right) // 2  # This finds the middle position of the search area, returns a whole number
        mid_record = records[mid]  # This grabs the middle record from the list

        steps.append({  # This saves information about the current step
            "mid_index": mid,  # Which position did we check?
            "checked_id": mid_record["record_id"],  # Which ID did we look at?
            "left": left,  # The current search boundaries
            "right": right,  # Another one of the current search boundaries | How Binary Search shrinks the search area
        })

        if mid_record["record_id"] == target_id:  # Did we find the correct ID? => Yes = Search is finished
            end_time = time.time()  # Stops the stopwatch
            return mid_record, steps, end_time - start_time
            # Returns the found record, all search steps, total search time

        elif mid_record["record_id"] < target_id:  # Is the middle ID too small?
            left = mid + 1  # This moves the left boundary, Throws away the entire left half
        else:  # Is the middle ID too big?
            right = mid - 1  # Moves the right boundary, Throws away the right half

    end_time = time.time()
    return None, steps, end_time - start_time  # If the loop ends, the record doesn’t exist

# ------------------------------------------------------------

min_id, max_id = show_range(records)  # This runs the show_range() function, gets smallest ID and biggest ID
st.info(f"Valid Record ID range: {min_id} to {max_id}")  # This shows users the allowed search range

target_id = st.number_input(
    "Enter a Record ID to search:",
    min_value=min_id,  # These stop users from entering impossible IDs
    max_value=max_id,
    step=1  # This makes the arrows increase/decrease by 1
)

search = st.button("🔍 Search Record")  # This creates the search button, When clicked => search becomes True

if search:  # Once search button is clicked / search changes from True to False

    st.subheader("Searching...")  # This shows users the app is working

    result, steps, elapsed = binary_search_steps(records, target_id)  # This actually RUNS the Binary Search function
    # Then stores: results, steps, elapsed time

    for i, step in enumerate(steps):  # This loops through every saved step | enumerate() gives: step number, step data
        st.write(f"### Step {i+1}")  # Shows Step 1, Step 2, Step 3, etc.
        st.write(f"Checking index: **{step['mid_index']}**")  # This shows which middle position was checked
        st.write(f"Record ID checked: **{step['checked_id']}**")  # This shows Record ID of middle position
        st.write(f"Search range: {step['left']} → {step['right']}")  # This shows how the search area shrinks
        st.write("---")

    if result:  # Did we find something?
        st.success("Record Found!")
        st.write("**ID:**", result["record_id"])
        st.write("**Name:**", result["name"])
        st.write("**Crime:**", result["crime"])
    else:
        st.error("Record not found.")

    st.write(f"⏱ Time taken: {elapsed:.6f} seconds")  # This shows how long the search took, show 6 decimal places
    st.write(f"🔢 Steps taken: {len(steps)}")  # This shows how many steps Binary Search needed

# Run with "cd Algorithms-Binary-Search/Crime-Record-Lookup-System" and then "streamlit run app.py"