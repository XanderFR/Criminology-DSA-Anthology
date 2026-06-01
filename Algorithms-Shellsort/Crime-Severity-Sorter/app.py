# ABOUT: An interactive Streamlit application that visualizes the Shell Sort algorithm by sorting crime data
# step-by-step, helping users understand how different crime metrics affect ordering and algorithm performance.
# Built with: Python, Streamlit, Pandas

# ---------------------------------------------------------
# IMPORTS (these bring in tools we need)
# ---------------------------------------------------------
import streamlit as st   # builds the web app
import pandas as pd      # helps us work with tables (like Excel)
import time              # lets us pause for animation effects


# ---------------------------------------------------------
# PAGE SETUP
# ---------------------------------------------------------
# This sets how the web page looks when it opens
# ---------------------------------------------------------
st.set_page_config(
    page_title="Crime Severity Sorter",  # name on browser tab
    layout="wide"                        # makes page wide like a dashboard
)

# ---------------------------------------------------------
# TITLE OF THE APP
# ---------------------------------------------------------
st.title("🚔 Crime Severity Sorter")

st.write("This app shows how Shell Sort works using crime data.")
st.write("You can watch how the algorithm sorts step by step!")

# ---------------------------------------------------------
# HOW TO USE THIS APP (USER GUIDE SECTION)
# ---------------------------------------------------------
st.subheader("📘 How to Use This App")

st.markdown("""
Follow these simple steps to use the **Crime Severity Sorter**:

---

### 1. Upload Your Data (Optional)
- Use the sidebar on the left
- Upload a CSV file with crime data
- If you do NOT upload a file, the app will use built-in sample data

---

### 2. Choose What to Sort By
Pick one of these options:
- **severity** → how serious the crime is  
- **frequency** → how often it happens  
- **arrest_rate** → how often criminals are caught  

---

### 3. Choose Sorting Order
- **Ascending** → smallest to biggest  
- **Descending** → biggest to smallest  

---

### 4. Adjust Animation Speed
- Use the slider to control how fast the sorting animation runs
- Slower speed = easier to understand each step

---

### 5. Run the Algorithm
- Click the **▶ Run Shell Sort** button
- Watch how the algorithm sorts crimes step by step

---

### 6. Understand the Results
After sorting, you will see:
- The final sorted crime table  
- Number of comparisons made  
- Number of swaps performed  

---

💡 **Tip:** Try changing the sorting option and run it again to see how results change!
""")

st.divider()

# ---------------------------------------------------------
# SIDEBAR (LEFT PANEL CONTROLS)
# ---------------------------------------------------------
st.sidebar.header("⚙️ Controls")

# Let user upload a CSV file
# It lets the user upload their own file so the app can use real crime data instead of fake sample data
uploaded_file = st.sidebar.file_uploader(
    "Upload crime CSV file",
    type=["csv"]
)

# Let user choose what to sort by
# It lets the user choose what they want to sort the data by (like how serious crimes are or how often they happen)
sort_column = st.sidebar.selectbox(
    "Sort by:",
    ["severity", "frequency", "arrest_rate"]
)

# Let user choose sorting direction
sort_order = st.sidebar.radio(
    "Order:",
    ["Ascending", "Descending"]
)

# Speed of animation
speed = st.sidebar.slider(
    "Animation speed (seconds)",
    0.1, 2.0, 0.5
)


# ---------------------------------------------------------
# DEFAULT DATA (used if no file is uploaded)
# ---------------------------------------------------------
default_data = [
    {"crime": "Theft", "severity": 3, "frequency": 120, "arrest_rate": 70},
    {"crime": "Fraud", "severity": 5, "frequency": 80, "arrest_rate": 55},
    {"crime": "Assault", "severity": 7, "frequency": 45, "arrest_rate": 65},
    {"crime": "Robbery", "severity": 8, "frequency": 20, "arrest_rate": 60},
    {"crime": "Homicide", "severity": 10, "frequency": 5, "arrest_rate": 90},
]


# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------
# If user uploads a file → use it
# Otherwise → use default data
# ---------------------------------------------------------
if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.DataFrame(default_data)


# ---------------------------------------------------------
# SHOW ORIGINAL DATA
# ---------------------------------------------------------
st.subheader("📋 Original Crime Data")
st.dataframe(df)


# ---------------------------------------------------------
# STATISTICS (we count things here)
# ---------------------------------------------------------
comparisons = 0  # It creates a counter to track how many comparisons the sorting algorithm makes
swaps = 0  # It creates a counter to track how many times items are moved around


# ---------------------------------------------------------
# PLACEHOLDERS (for live updates)
# ---------------------------------------------------------
status_box = st.empty()  # It creates an empty space where we can later show messages while sorting happens
table_box = st.empty()  # It creates an empty space where we will update the table live during sorting
stats_box = st.empty()  # It creates an empty space where we show live stats like swaps and comparisons


# ---------------------------------------------------------
# SHELL SORT FUNCTION
# ---------------------------------------------------------
def shell_sort(data, column, descending=False):

    global comparisons, swaps  # It lets the function use and update the counters from outside the function

    n = len(data)  # It counts how many items are in the list so the algorithm knows its size

    # start with a big gap
    gap = n // 2  # It starts sorting with a big step size (gap) so far-apart items get compared first

    # keep shrinking the gap | It keeps running the sorting process until the gap becomes zero
    while gap > 0:

        status_box.info(f"Current gap: {gap}")  # It shows the user what the current sorting step size is

        # go through list
        for i in range(gap, n):  # It goes through each item in the list, starting from the gap position

            temp = data[i]  # It temporarily saves the current item so we don’t lose it while moving things around
            j = i  # It sets a pointer so we can move backward through the list

            # compare items gap apart
            while j >= gap:  # It checks items behind the current one to see if they need rearranging

                comparisons += 1  # It counts one more comparison so we know how much work the algorithm is doing

                left = data[j - gap][column]  # It grabs the value of the item behind the current one
                current = temp[column]  # It gets the value of the item we are trying to place correctly

                # decide if we should swap
                if descending:  # It checks if we want big-to-small sorting
                    should_swap = left < current  # If sorting descending, we swap when the left value is smaller
                else:  # If we are not doing descending, we do normal sorting rules instead
                    should_swap = left > current  # We swap if the left value is bigger than the current one

                if not should_swap:  # If we don’t need to swap, we stop checking further
                    break

                # move item forward
                data[j] = data[j - gap]  # It moves a bigger/smaller item forward to make space
                swaps += 1

                j -= gap  # It moves backward in the list by the gap size to continue checking

                # show live update
                # It updates the table on the screen so users can watch sorting happen live
                table_box.dataframe(pd.DataFrame(data))

                # It shows live numbers so users can see how much work the algorithm is doing
                stats_box.write(f"Comparisons: {comparisons} | Swaps: {swaps}")

                time.sleep(speed)  # It pauses the program so the animation doesn’t go too fast

            data[j] = temp  # It puts the saved item into its correct position

        gap //= 2  # It makes the gap smaller so the sorting becomes more detailed each round

    return data  # It sends back the fully sorted data when everything is done


# ---------------------------------------------------------
# START BUTTON
# ---------------------------------------------------------
if st.button("▶ Run Shell Sort"):

    # reset counters
    comparisons = 0
    swaps = 0

    # convert table into list of dictionaries so the sorting function can work with it easily
    data = df.to_dict("records")

    st.subheader("🔄 Sorting in Progress...")

    # run algorithm
    sorted_data = shell_sort(
        data,
        sort_column,
        descending=(sort_order == "Descending")
    )

    # show final result
    st.subheader("✅ Sorted Data")
    st.dataframe(pd.DataFrame(sorted_data))

    st.subheader("📊 Final Stats")
    st.write("Total comparisons:", comparisons)
    st.write("Total swaps:", swaps)


# ---------------------------------------------------------
# EXPLANATION SECTION
# ---------------------------------------------------------
st.subheader("🧠 What is Shell Sort?")

st.write("1. It starts by comparing far-apart items.")
st.write("2. Then it slowly reduces the gap.")
st.write("3. Finally it sorts like a normal insertion sort.")
st.write("4. This makes it faster than simple sorting methods.")

# Run with "cd Algorithms-Shellsort/Crime-Severity-Sorter" and then "streamlit run app.py"
