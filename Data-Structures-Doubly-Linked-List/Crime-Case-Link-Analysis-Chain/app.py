# ABOUT: A Streamlit app that demonstrates a doubly linked list by allowing users to add, connect, and navigate crime
# cases forward and backward through an interactive case chain interface.
# Built with: Python, Streamlit


# we import streamlit so we can build a simple web app
import streamlit as st

# -------------------------------
# STEP 1: CREATE A NODE (ONE CASE)
# -------------------------------

# this class represents ONE crime case
class CaseNode:  # To create a blueprint for one crime case
    def __init__(self, case_id, description):  # To set up a new case whenever we create one
        # this is the name or ID of the case
        self.case_id = case_id  # This is like putting a name tag on the case

        # this is a short explanation of the case
        self.description = description  # This is like writing a little note about what happened in the case

        # this will point to the NEXT case in the chain (like moving forward =>)
        # Imagine train cars connected together
        self.next = None  # Right now, this train car is not connected to another car yet

        # this will point to the PREVIOUS case in the chain (like going back <=)
        # To prepare a place for the previous case
        self.prev = None  # I don’t know what train car is behind me yet.


# ----------------------------------------
# STEP 2: CREATE THE DOUBLY LINKED LIST
# ----------------------------------------

# this class manages ALL the cases together
class CaseLinkedList:  # One case is one train car, This class controls the whole train
    def __init__(self):  # When you build a new train track, this prepares it before any train cars are added
        # the first case in the chain (the "start")
        self.head = None  # To store the first case in the chain | Which train car is at the very front?

        # the last case in the chain (the "end")
        self.tail = None  # To store the last case in the chain | Which train car is at the very end?

    # this function adds a new case to the END of the chain
    def add_case(self, case_id, description):
        # we create a new case (node)
        new_case = CaseNode(case_id, description)

        # if there are NO cases yet
        if self.head is None:  # Do we have zero train cars right now?
            # this new case becomes the first AND last
            self.head = new_case  # If this is the first train car ever, it becomes the front car
            self.tail = new_case  # If there is only ONE train car, it is BOTH: the first and the last
        else:
            # connect the current last case to the new one
            self.tail.next = new_case  # This hooks the last train car to the new train car

            # connect the new case back to the old last case
            new_case.prev = self.tail  # Now the new train car knows: "Who is behind me?"

            # move the "tail" to the new case
            self.tail = new_case  # The newest train car is now the end of the train


# ----------------------------------------
# STEP 3: SET UP MEMORY (SESSION STATE)
# ----------------------------------------

# this makes sure the list stays saved while the app runs
if "case_list" not in st.session_state:  # Did we already save our train?
    # create a new linked list
    st.session_state.case_list = CaseLinkedList()  # If there’s no train yet, make a new empty train

# this keeps track of which case we are currently looking at
if "current_case" not in st.session_state:  # To check whether we already know which case the user is viewing | Which
    # train car are we standing in?
    st.session_state.current_case = None  # To say that no case is selected yet | At the beginning, nobody is inside any
    # train car yet

# =========================================================
# LOAD DEMO DATA
# =========================================================

def loadDemoCases(case_list):

    demo_cases = [
        ("C001", "Burglary at downtown store"),
        ("C002", "Cyber fraud investigation opened"),
        ("C003", "Suspicious bank transfer detected"),
        ("C004", "Phone theft reported"),
        ("C005", "Ransomware attack on company servers"),
        ("C006", "Identity theft case filed"),
        ("C007", "Missing laptop from office"),
        ("C008", "Dark web activity traced"),
    ]

    for case_id, description in demo_cases:

        case_list.add_case(case_id, description)

# ----------------------------------------
# STEP 4: APP TITLE
# ----------------------------------------

# this shows the title at the top of the app
st.title("🔗 Crime Case Link Analysis Chain")

# simple explanation for the user
st.write("This tool lets you connect crime cases like a chain and move forward or backward between them.")

# ----------------------------------------
# STEP 0: APP INSTRUCTIONS (NEW SECTION)
# ----------------------------------------

# this shows a big title for instructions
st.title("📘 How to Use This App")

# simple step-by-step instructions for users
st.markdown("""
### Follow these steps:

1. **Add a new case**
   - Type a Case ID (example: C001)
   - Type a short description
   - Click **"Add Case"**

2. **Add more cases**
   - Each new case will be connected to the previous one like a chain

3. **Navigate through cases**
   - Click **"Go to Next Case"** to move forward
   - Click **"Go to Previous Case"** to move backward

4. **Understand the connections**
   - Each case shows:
     - The case before it (previous)
     - The case after it (next)

💡 Think of it like a train:
- Each case is a train car
- You can move forward and backward between cars
""")

# add a visual divider
st.divider()

# =========================================================
# QUICK TEST DATA
# =========================================================

st.subheader("🧪 Quick Testing")

if st.button("Load Demo Cases"):

    case_list = st.session_state.case_list

    if case_list.head is None:

        loadDemoCases(case_list)

        # set current case to head automatically
        st.session_state.current_case = case_list.head

        st.success("Demo cases loaded successfully!")

    else:

        st.warning(
            "Case list already contains data. Refresh app to reload."
        )

# ----------------------------------------
# STEP 5: ADD NEW CASE
# ----------------------------------------

st.subheader("➕ Add a New Case")

# input box for case ID
case_id = st.text_input("Enter Case ID")

# input box for description
description = st.text_input("Enter Case Description")

# button to add the case
if st.button("Add Case"):
    # only add if both fields are filled
    if case_id and description:  # Did the user fill in BOTH boxes?
        # add case to the linked list
        st.session_state.case_list.add_case(case_id, description)  # This adds another train car to the chain

        # if this is the first case, set it as current
        if st.session_state.current_case is None:  # Are we adding the first train car ever?
            st.session_state.current_case = st.session_state.case_list.head  # To set the current case to the first case

        # show success message
        st.success("Case added!")
    else:
        # show error if missing info
        st.error("Please fill in both fields.")

# ----------------------------------------
# STEP 6: NAVIGATION BUTTONS
# ----------------------------------------

st.subheader("🔍 Navigate Cases")

# create two columns for buttons
col1, col2 = st.columns(2)

# BACK BUTTON
with col1:
    if st.button("⬅️ Go to Previous Case"):
        # check if we can go back
        if st.session_state.current_case and st.session_state.current_case.prev:
            # move to previous case
            st.session_state.current_case = st.session_state.current_case.prev

# NEXT BUTTON
with col2:
    if st.button("➡️ Go to Next Case"):
        # check if we can go forward
        if st.session_state.current_case and st.session_state.current_case.next:
            # move to next case
            st.session_state.current_case = st.session_state.current_case.next

# ----------------------------------------
# STEP 7: SHOW CURRENT CASE
# ----------------------------------------

st.subheader("📄 Current Case")

# check if there is a case to show
if st.session_state.current_case:
    # show the case ID
    st.write("Case ID:", st.session_state.current_case.case_id)

    # show the description
    st.write("Description:", st.session_state.current_case.description)

    # show what case is BEFORE this one
    if st.session_state.current_case.prev:
        st.write("⬅️ Previous Case:", st.session_state.current_case.prev.case_id)
    else:
        st.write("⬅️ Previous Case: None")

    # show what case is AFTER this one
    if st.session_state.current_case.next:
        st.write("➡️ Next Case:", st.session_state.current_case.next.case_id)
    else:
        st.write("➡️ Next Case: None")

else:
    # message if no cases exist yet
    st.info("No cases yet. Add one above!")

# Run with "cd Data-Structures-Doubly-Linked-List/Crime-Case-Link-Analysis-Chain" and then "streamlit run app.py"