# ABOUT: A forensic chain-of-custody tracking web app that uses a custom singly linked list data structure to record,
# validate, and visualize evidence handling events.
# Built with: Python, Streamlit


# We import Streamlit so we can build a web app easily
import streamlit as st

# We import datetime so we can work with dates and times
from datetime import datetime


# ==========================================
# 🧩 STEP 1: DEFINE OUR NODE (ONE EVENT)
# ==========================================
class Node:
    def __init__(self, data):
        # "data" is all the information about ONE custody event
        # (like who handled the evidence, when, where, etc.)
        self.data = data

        # This is the pointer to the NEXT node in the list
        # At the beginning, it points to nothing (None)
        self.next = None  # Because every node needs to know: "Who comes after me?"


# ==========================================
# 🔗 STEP 2: DEFINE OUR LINKED LIST
# ==========================================
class LinkedList:  # Because we want a whole chain of connected nodes
    def __init__(self):
        # The head is the FIRST node in the list
        # At the start, we have no nodes, so head = None
        self.head = None

    def append(self, data):
        """
        This function adds a new node to the END of the list
        """

        # First, we create a new node using the data
        new_node = Node(data)

        # If the list is empty (no head yet)
        if self.head is None:
            # Then this new node becomes the first node (head)
            self.head = new_node
            return  # We stop here because we're done

        # If we already have nodes, we need to walk to the end
        current = self.head  # Start at the head

        # Keep moving forward until we reach the last node
        while current.next:  # As long as there’s another node ahead:
            current = current.next  # keep walking | This moves us to the next node | Stepping to the next train car

        # Now "current" is the last node
        # So we connect it to the new node
        current.next = new_node

    def to_list(self):
        """
        This function turns the linked list into a normal Python list
        (ONLY for display purposes in Streamlit)
        """

        elements = []  # This will store our results

        current = self.head  # Start at the beginning

        # Move through the list one node at a time
        while current:  # When current becomes None, we stop
            # Add the node's data into our list
            elements.append(current.data)

            # Move to the next node
            current = current.next

        return elements  # Return the full list

    def validate(self):
        """
        This function checks if the chain of custody makes sense
        """

        issues = []  # We store any problems here

        current = self.head  # Start at the first node
        prev_time = None     # We'll remember the previous time to compare
        index = 0            # This helps us know which step we're on

        # Go through each node one by one
        while current:
            data = current.data  # Get the data inside the node

            # ❌ Check 1: Missing handler name
            if not data["handler"]:
                issues.append(f"Step {index}: Missing handler name")

            # ❌ Check 2: Time going backwards (this is bad!)
            if prev_time and data["time"] < prev_time:
                issues.append(f"Step {index}: Time goes backwards ❌")

            # ❌ Check 3: First event must be "Collected"
            if index == 0 and data["action"] != "Collected":
                issues.append("First event should be 'Collected'")  # Because evidence has to be collected before
                # anything else

            # Save current time so we can compare with the next node
            prev_time = data["time"]

            # Move to the next node
            current = current.next

            # Increase step count
            index += 1

        return issues  # Return all found problems


# ==========================================
# 💾 STEP 3: STORE MULTIPLE CHAINS
# ==========================================

# We use Streamlit's session_state to remember data
# even when the page refreshes

if "chains" not in st.session_state:  # This checks: Do we already have storage for evidence chains?
    # This dictionary will store ALL evidence chains
    # Example:
    # {
    #   "EVID001": LinkedList(),
    #   "EVID002": LinkedList()
    # }
    st.session_state.chains = {}

def load_dummy_evidence_data():

    # optional reset so you can reload cleanly
    st.session_state.chains = {}

    # ==========================================
    # CASE 1: NORMAL CLEAN CHAIN
    # ==========================================
    ll1 = LinkedList()

    ll1.append({
        "handler": "Officer Maria Lopez",
        "location": "Downtown Crime Scene",
        "action": "Collected",
        "time": datetime(2026, 5, 1, 9, 15),
        "condition": "Blood-stained knife recovered"
    })

    ll1.append({
        "handler": "Detective James Carter",
        "location": "Evidence Transport Unit",
        "action": "Transferred",
        "time": datetime(2026, 5, 1, 11, 30),
        "condition": "Sealed bag intact"
    })

    ll1.append({
        "handler": "Forensic Lab Tech A. Singh",
        "location": "Forensic Lab",
        "action": "Analyzed",
        "time": datetime(2026, 5, 2, 14, 0),
        "condition": "Fingerprint analysis completed"
    })

    ll1.append({
        "handler": "Evidence Locker System",
        "location": "Secure Storage",
        "action": "Stored",
        "time": datetime(2026, 5, 2, 16, 45),
        "condition": "Locked in vault A-12"
    })

    st.session_state.chains["EVID-1001"] = ll1

    # ==========================================
    # CASE 2: INTENTIONALLY BAD CHAIN (FOR TESTING VALIDATION)
    # ==========================================
    ll2 = LinkedList()

    ll2.append({
        "handler": "",
        "location": "Back Alley",
        "action": "Transferred",  # ❌ should start with Collected
        "time": datetime(2026, 5, 3, 10, 0),
        "condition": "Unverified transfer"
    })

    ll2.append({
        "handler": "Unknown Officer",
        "location": "Station",
        "action": "Analyzed",
        "time": datetime(2026, 5, 3, 9, 0),  # ❌ time goes backwards
        "condition": "Tampered sample suspected"
    })

    st.session_state.chains["EVID-9999"] = ll2

    # ==========================================
    # CASE 3: SIMPLE SHORT CHAIN
    # ==========================================
    ll3 = LinkedList()

    ll3.append({
        "handler": "Officer Brian Cole",
        "location": "Traffic Stop",
        "action": "Collected",
        "time": datetime(2026, 5, 4, 8, 10),
        "condition": "Seized phone"
    })

    ll3.append({
        "handler": "Evidence Room",
        "location": "Police Station",
        "action": "Stored",
        "time": datetime(2026, 5, 4, 9, 0),
        "condition": "Logged and secured"
    })

    st.session_state.chains["EVID-2042"] = ll3


# ==========================================
# 🖥️ UI STARTS HERE
# ==========================================

st.set_page_config(
    page_title="Chain of Evidence Tracker"
)

# Title at the top of the app
st.title("🔗 Chain of Evidence Tracker")

# ==========================================
# 📘 HOW TO USE THIS APP
# ==========================================

st.markdown("""
## 📘 How to Use This App

This app tracks how evidence moves from person to person (called a **chain of custody**).

---

### Step 1: Create a New Evidence Chain
- Fill in the form under **"Create New Evidence Chain"**
- Enter:
  - Evidence ID (must be unique)
  - Handler (who collected it)
  - Location
  - Action → should usually be **"Collected"**
  - Date & Time
  - Condition notes
- Click **"Create Evidence Chain"**

---

### Step 2: Add More Events
- Go to **"Add Custody Event"**
- Select your Evidence ID
- Add new steps like:
  - Transferred
  - Analyzed
  - Stored
- Click **"Add Event"**

💡 Each new event is added to the END of the chain (like a linked list)

---

### Step 3: View the Chain
- Go to **"View Chain"**
- Select an Evidence ID
- You will see:
  - 📋 A table of all events
  - 🔗 A visual chain (like: Collected → Transferred → Stored → None)

---

### Step 4: Validate the Chain
- Go to **"Validate Chain"**
- Select your Evidence ID
- Click **"Run Validation"**

The app will check for:
- Missing handler names
- Time going backwards (invalid)
- First event not being "Collected"

---

💡 How it works:
- Each event is a **node**
- Nodes are connected in a **linked list**
- The app checks if the chain makes logical sense

---

💡 Try this:
- Create a chain
- Add events out of order (wrong time)
- Run validation to see errors
""")

st.divider()

# Small description under the title
st.write("Track how evidence moves from person to person using a singly linked list.")


# ==========================================
# 📦 CREATE NEW EVIDENCE (FIRST NODE)
# ==========================================

st.header("📦 Create New Evidence Chain")

st.header("🧪 Demo Data")

if st.button("Load Dummy Evidence Chains"):
    load_dummy_evidence_data()
    st.success("Dummy evidence chains loaded!")

# A form groups inputs together and lets us submit them all at once
# clear_on_submit=True means inputs will RESET automatically
with st.form("create_form", clear_on_submit=True):

    # Text input for evidence ID
    evidence_id = st.text_input("Evidence ID")

    # Text input for handler name
    handler = st.text_input("Initial Handler")

    # Where the evidence is
    location = st.text_input("Location")

    # Dropdown for action type
    action = st.selectbox("Action", ["Collected", "Transferred", "Analyzed", "Stored"])

    # Date and time picker
    time = st.datetime_input("Date & Time", value=datetime.now())

    # Notes about the condition
    condition = st.text_input("Condition Notes")

    # Submit button
    submitted = st.form_submit_button("Create Evidence Chain")

    # What happens when user clicks submit
    if submitted:

        # Check if this evidence ID already exists
        if evidence_id in st.session_state.chains:
            st.warning("⚠️ Evidence ID already exists!")

        else:
            # Create a new linked list
            ll = LinkedList()

            # Add the FIRST node (head)
            ll.append({
                "handler": handler,  # Stores who handled the evidence
                "location": location,  # Stores where the evidence is
                "action": action,  # Stores what happened to the evidence
                "time": time,  # Stores when the event happened
                "condition": condition  # Stores notes about the evidence condition
            })

            # Store it in our dictionary
            st.session_state.chains[evidence_id] = ll

            st.success("✅ Evidence chain created!")


# ==========================================
# ➕ ADD NEW EVENT (ADD NODE TO END)
# ==========================================

st.header("➕ Add Custody Event")

# Only show this if we already have chains
if st.session_state.chains:

    with st.form("add_form", clear_on_submit=True):

        # Choose which evidence chain to add to
        selected_id = st.selectbox("Select Evidence ID", list(st.session_state.chains.keys()))

        handler2 = st.text_input("Handler Name")
        location2 = st.text_input("Location")
        action2 = st.selectbox("Action", ["Transferred", "Analyzed", "Stored"])
        time2 = st.datetime_input("Date & Time", value=datetime.now())
        condition2 = st.text_input("Condition Notes")

        submitted2 = st.form_submit_button("Add Event")

        if submitted2:
            # Append new node to the selected linked list
            st.session_state.chains[selected_id].append({
                "handler": handler2,
                "location": location2,
                "action": action2,
                "time": time2,
                "condition": condition2
            })

            st.success("✅ Event added!")

else:
    st.info("Create an evidence chain first.")


# ==========================================
# 👀 VIEW THE CHAIN
# ==========================================

st.header("👀 View Chain")

if st.session_state.chains:

    # Let user pick which chain to view
    selected_view = st.selectbox("Choose Evidence to View", list(st.session_state.chains.keys()))

    # Get the linked list
    chain = st.session_state.chains[selected_view]

    # Convert it to a normal list for display
    data_list = chain.to_list()

    # Show as a table
    st.subheader("📋 Chain Table")
    st.dataframe(data_list)

    # Show as arrows (to visualize linked list)
    st.subheader("🔗 Linked List View")

    arrow_view = ""

    # Build something like: [Collected] → [Transferred] → None
    for i, item in enumerate(data_list):  # Loops through every event one by one
        arrow_view += f"[{item['action']}]"

        # Add arrow if it's not the last node
        if i < len(data_list) - 1:  # Checks if this is NOT the last node
            arrow_view += " → "

    # End of list
    arrow_view += " → None"

    st.code(arrow_view)

else:
    st.info("No chains to display.")


# ==========================================
# ✅ VALIDATE THE CHAIN
# ==========================================

st.header("✅ Validate Chain")

if st.session_state.chains:

    selected_val = st.selectbox("Choose Evidence to Validate", list(st.session_state.chains.keys()))

    chain = st.session_state.chains[selected_val]

    # Button to run validation
    if st.button("Run Validation"):

        # Run our validation function
        issues = chain.validate()

        if not issues:
            st.success("🎉 No issues found! Chain is valid.")
        else:
            st.error("⚠️ Issues detected:")

            # Show each issue
            for issue in issues:
                st.write("-", issue)

else:
    st.info("No chains to validate.")

# Run with "cd Data-Structures-Linked-List/Chain-of-Evidence-Tracker" and then "streamlit run app.py"