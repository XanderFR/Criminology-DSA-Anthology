# ABOUT: An interrogation analysis app that uses a stack data structure to track, compare, and detect contradictions in
# suspect statements over time.
# Built with: Python, Streamlit

# we import streamlit so we can build the web app interface
import streamlit as st

# we import difflib so we can compare two statements word-by-word
import difflib


# -------------------------------
# PAGE TITLE + INTRO
# -------------------------------

st.set_page_config(
    page_title="Interrogation Analyzer (Stack-Based)"
)

# this creates the big title of the app
st.title("🧠 Interrogation Analyzer (Stack-Based)")

# -------------------------------
# 📘 HOW TO USE THIS APP
# -------------------------------

st.markdown("""
## 📘 How to Use This App

This app tracks how a suspect’s story changes over time using a **stack (Last-In, First-Out)**.

---

### Step 1: Add Statements
- Type a suspect statement in the input box  
  (example: "I was at home")
- Click **"Add Statement"**
- Each new statement is added on top of the stack

---

### Step 2: View the Statement Stack
- The newest statement appears at the top
- Older statements move down the list
- Think of it like stacking books:
  - Last one added is on top

---

### Step 3: Undo Mistakes
- Click **"Undo Last Statement"**
- This removes the most recent statement (top of the stack)

---

### Step 4: Clear Everything
- Click **"Clear All Statements"** to reset the investigation

---

### Step 5: Compare Statements
- Once you add at least 2 statements:
  - The app compares the last two
  - Shows:
    - ✅ Words added
    - ❌ Words removed

---

### Step 6: Check for Contradictions
- The app looks for simple conflicts like:
  - "home" vs "bar"
  - "yes" vs "no"
- If detected, it will show a warning

---

💡 How it works:
- The app uses a **stack data structure**
- Last statement added = first one analyzed or removed
- This mimics real interrogation updates over time

---

💡 Try this:
- Add: "I was at home"
- Then add: "I was at the bar"
- Watch how the app detects changes and contradictions
""")

st.divider()

# this explains what the app does in simple words
st.write("Track suspect statements and analyze how their story changes over time.")


# -------------------------------
# SESSION STATE (OUR MEMORY SYSTEM)
# -------------------------------

# session_state is like the app's brain memory
# it remembers data even when Streamlit refreshes the page

if "statements_stack" not in st.session_state:  # It checks if we already have a memory list for statements
    # this is our STACK (a list that behaves like LIFO)
    st.session_state.statements_stack = []  # It creates an empty list to store statements if it doesn’t exist yet

if "input_box" not in st.session_state:  # It checks if we already remember what the user typed
    # this stores whatever the user types in the input box
    st.session_state.input_box = ""  # It creates an empty text box memory so typing can be stored

def load_dummy_data():
    dummy_statements = [
        "I was at home alone watching TV",
        "I was at the bar with friends",
        "I went outside for a walk",
        "I stayed inside all evening",
        "Yes I saw him at home"
    ]

    # optionally clear existing data first (recommended for testing)
    st.session_state.statements_stack = []

    # push all dummy statements into the stack
    for statement in dummy_statements:
        st.session_state.statements_stack.append(statement)


# -------------------------------
# FUNCTION: ADD STATEMENT
# -------------------------------

# this function runs when we click the "Add Statement" button
def add_statement():

    # we get what the user typed
    text = st.session_state.input_box

    # we check if it's not empty
    if text.strip() != "":

        # push statement onto the stack (LIFO: last in, first out)
        st.session_state.statements_stack.append(text)

        # clear the input box safely
        st.session_state.input_box = ""

    else:  # It handles the case where the user didn’t type anything
        # show warning if nothing was typed
        st.warning("Please enter a statement first.")


# -------------------------------
# INPUT BOX (CONTROLLED BY STATE)
# -------------------------------

# this is the text box the user types into
st.text_input(
    "Enter a suspect statement:",
    key="input_box"
)


# this button adds the statement using our function above
st.button("Add Statement", on_click=add_statement)


# -------------------------------
# UNDO LAST STATEMENT (POP)
# -------------------------------

def undo_statement():

    # check if stack has something
    if st.session_state.statements_stack:

        # remove the last item (LIFO rule)
        st.session_state.statements_stack.pop()

    else:
        # nothing to undo
        st.warning("No statements to undo.")


# button that triggers undo function
st.button("Undo Last Statement", on_click=undo_statement)


# -------------------------------
# CLEAR EVERYTHING
# -------------------------------

def clear_all():

    # reset the stack to empty
    st.session_state.statements_stack = []


# button to clear everything
st.button("Clear All Statements", on_click=clear_all)

if st.button("🧪 Load Dummy Test Data"):
    load_dummy_data()
    st.success("Dummy statements loaded into stack!")


# -------------------------------
# DISPLAY STACK
# -------------------------------

st.subheader("📚 Statement Stack (Newest First)")

# if no statements exist
if not st.session_state.statements_stack:
    st.info("No statements yet.")

else:
    # we reverse the stack so newest appears at top
    # It loops through statements from newest to oldest
    for i, statement in enumerate(reversed(st.session_state.statements_stack)):

        # display each statement with numbering
        st.write(f"{i+1}. {statement}")


# -------------------------------
# COMPARE LAST TWO STATEMENTS
# -------------------------------

st.subheader("🔍 Statement Changes")

# we need at least 2 statements to compare
if len(st.session_state.statements_stack) >= 2:

    # get latest statement
    current = st.session_state.statements_stack[-1]

    # get previous statement
    previous = st.session_state.statements_stack[-2]  # It gets the one before the newest

    # show both for clarity
    st.write("Previous:", previous)
    st.write("Current:", current)

    # split into words for comparison
    prev_words = previous.split()
    curr_words = current.split()

    # generate differences using difflib
    # It compares the two word lists and finds differences
    # Like a detective spotting changes
    diff = difflib.ndiff(prev_words, curr_words)

    # store readable output
    result = ""

    # loop through differences
    for word in diff:

        # removed words
        if word.startswith("- "):
            result += f"❌ {word[2:]} "

        # added words
        elif word.startswith("+ "):
            result += f"✅ {word[2:]} "

    # show final diff result
    st.write("Changes detected:")
    st.write(result)

else:
    # not enough data yet
    st.info("Add at least 2 statements to compare changes.")


# -------------------------------
# SIMPLE CONTRADICTION CHECK
# -------------------------------

st.subheader("⚠️ Possible Contradictions")

# simple word pairs that may conflict
contradictions = [
    ("home", "bar"),
    ("alone", "friends"),
    ("inside", "outside"),
    ("yes", "no")
]

# only check if we have enough data
if len(st.session_state.statements_stack) >= 2:

    # compare last two statements
    current = st.session_state.statements_stack[-1].lower()
    previous = st.session_state.statements_stack[-2].lower()

    # track if we found anything
    found = False  # It starts by saying "we found no contradictions yet."

    # check each contradiction pair
    for a, b in contradictions:

        # if opposite words appear across statements
        # It checks if opposite ideas appear in different statements
        # Like spotting a story change
        if (a in previous and b in current) or (b in previous and a in current):

            st.warning(f"Possible contradiction: '{a}' vs '{b}'")  # It warns the user that something doesn’t match
            found = True  # It records that a contradiction was found

    # if nothing found
    if not found:  # It checks if nothing suspicious was found
        st.success("No obvious contradictions detected.")

else:
    st.info("Need at least 2 statements to check contradictions.")

# Run with "cd Data-Structures-Stack/Interrogation-Analyzer" and then "streamlit run app.py"