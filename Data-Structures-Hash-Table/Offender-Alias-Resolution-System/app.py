# ABOUT: A criminology-inspired hash table application that links offender aliases to real identities using fast
# key-value lookup.
# Built with: Python, Streamlit

# =========================================================
# OFFENDER ALIAS RESOLUTION SYSTEM
# =========================================================
#
# This project demonstrates a HASH TABLE
# inside a criminology identity-matching system.
#
# Everything is kept in ONE FILE for simplicity:
# 👉 app.py (Streamlit app)
#
# =========================================================
# WHAT THIS APP DOES (BIG IDEA)
# =========================================================
#
# Criminal investigators often deal with people
# who use MANY DIFFERENT NAMES (aliases).
#
# Example:
# - "Johnny Blaze"
# - "J.B."
# - "John Blaze"
#
# All of these can refer to ONE real person.
#
# This app helps connect those names together.
#
# =========================================================
# WHAT IS A HASH TABLE (SIMPLE EXPLANATION)
# =========================================================
#
# A hash table is like a SUPER FAST storage box.
#
# You give it a word (key):
#   "Johnny Blaze"
#
# It turns it into a number:
#   index = 4
#
# Then it stores the value at that index.
#
# This makes searching VERY fast.
#
# =========================================================
# WHY THIS MATTERS IN CRIMINOLOGY
# =========================================================
#
# Police databases are messy:
# - fake names
# - nicknames
# - spelling mistakes
#
# Hash tables help match aliases instantly
# instead of searching everything manually.
#
# =========================================================

import streamlit as st

# =========================================================
# PAGE SETUP
# =========================================================

st.set_page_config(
    page_title="Offender Alias Resolution System"
)

st.title("🧠 Offender Alias Resolution System")

# =========================================================
# HOW TO USE THIS APP
# =========================================================

st.subheader("📘 HOW TO USE THIS APP")

st.markdown("""

Welcome!

This system connects **fake names (aliases)**
to **real offender identities**.

---

# 🧠 STEP 1: CREATE OFFENDER PROFILE

You create the REAL person first.

You enter:
- Legal name
- Risk level
- Known associates

The system creates:
- Offender ID (example: OFF-1)

---

# 🔗 STEP 2: ADD ALIAS

You connect a nickname to a real person.

Example:
- "Johnny Blaze" → OFF-1

This is stored in a HASH TABLE.

---

# 🔍 STEP 3: RESOLVE ALIAS

Type ANY name.

The system:
- hashes the name
- finds its location
- returns the real identity

FAST INSTANT MATCH.

---

# 📊 STEP 4: VIEW DATABASE

See all real offenders:
- names
- risk level
- associates

---

# 🧠 SIMPLE IDEA

Alias → Hash Function → Index → Offender Profile

""")

st.divider()

# =========================================================
# HASH TABLE IMPLEMENTATION
# =========================================================

class HashTable:

    def __init__(self, size):

        # Number of slots in memory
        self.size = size

        # Empty table (like empty drawers)
        self.data = [None] * self.size  # This creates empty storage spaces

    # =====================================================
    # HASH FUNCTION
    # =====================================================

    def _hash(self, key):  # This creates the special machine that turns words into numbers

        # Turn word into number
        hash_value = 0  # We need a starting number before building the final hash | Like starting a score counter at 0
        # before adding points

        for i in range(len(key)):  # This loops through every letter in the word

            # Convert character to number | This is the actual math that creates the hash number
            hash_value = (
                hash_value  # This keeps adding the letters together into one total
                + ord(key[i])  # Turns a letter into a number
                * (i + 1)  # This gives different positions different importance | Otherwise: ABC and CBA too similar
            ) % self.size  # This keeps the answer small enough to fit inside the table

        return hash_value

    # =====================================================
    # SET (STORE DATA)
    # =====================================================

    def set(self, key, value):  # This creates the function that stores information | Stores alias with offender ID

        address = self._hash(key)

        # If empty slot
        if not self.data[address]:  # If empty, we can place data there immediately

            self.data[address] = [[key, value]]  # This stores the key and value together

        else:  # The slot is NOT empty

            # Check if key already exists
            for i in range(len(self.data[address])):  # This checks every item already inside that bucket

                if self.data[address][i][0] == key:  # Asks: "Does this key already exist?" | [0] means the key part

                    # overwrite existing value
                    self.data[address][i][1] = value  # If the key already exists, update its value
                    return  # This stops the function immediately after updating

            # collision case → add to list
            self.data[address].append([key, value])  # If another item already exists there, we add the new one to the
            # bucket list

    # =====================================================
    # GET (FIND DATA)
    # =====================================================

    def get(self, key):  # This creates the search function

        address = self._hash(key)  # We hash the key again to find the correct storage spot

        if self.data[address]:  # This checks whether anything exists in that slot

            for i in range(len(self.data[address])):  # This checks every item in the bucket

                if self.data[address][i][0] == key:  # This checks if we found the exact matching key

                    return self.data[address][i][1]  # This returns the stored value

        return None

    # =====================================================
    # REMOVE DATA
    # =====================================================

    def remove(self, key):  # This creates a delete function

        address = self._hash(key)  # We hash the key again to find the correct storage spot

        if self.data[address]:  # This checks whether anything exists in that slot

            for i in range(len(self.data[address])):  # This checks every item in the bucket

                if self.data[address][i][0] == key:  # This checks if we found the exact matching key

                    return self.data[address].pop(i)  # pop(i) removes the item from the list

        return None

    # =====================================================
    # GET ALL KEYS
    # =====================================================

    def all_keys(self):  # This creates a function that collects every key

        keys = []  # We need an empty basket to collect all keys

        for bucket in self.data:  # This checks every storage slot

            if bucket:  # Only search buckets that actually contain data

                for pair in bucket:  # Each bucket may contain multiple key-value pairs

                    keys.append(pair[0])  # Add the key into the results list

        return keys  # Send back the completed list of keys

    # =====================================================
    # GET ALL VALUES
    # =====================================================

    def all_values(self):  # This collects all stored values

        values = []  # Creates an empty basket for values

        for bucket in self.data:  # This checks every storage slot

            if bucket:  # Only search buckets that actually contain data

                for pair in bucket:  # Each bucket may contain multiple key-value pairs

                    values.append(pair[1])  # Adds the value part of the pair

        return values  # Returns all values together

    # =====================================================
    # DEBUG VIEW
    # =====================================================

    def debug_view(self):  # This creates a function for seeing the raw internal hash table

        return self.data  # Returns the full storage structure exactly as it exists in memory


# =========================================================
# STREAMLIT SESSION STATE
# =========================================================
#
# Streamlit refreshes every time you click something.
# So we store data in session_state so it doesn't reset.
#
# =========================================================

if "alias_table" not in st.session_state:  # This checks: "Do we already have a hash table saved?"
    st.session_state.alias_table = HashTable(10)  # If not, create a new hash table with 10 slots and saves it

if "offender_db" not in st.session_state:  # Checks whether the offender database already exists
    st.session_state.offender_db = {}  # Creates an empty dictionary for storing offender profiles

alias_table = st.session_state.alias_table  # Makes a shorter variable name for easier access
offender_db = st.session_state.offender_db  # Makes a shorter variable name for easier access

def load_dummy_data():
    # clear existing data (optional but recommended for testing resets)
    offender_db.clear()
    alias_table.data = [[] for _ in range(alias_table.size)]

    # -----------------------------
    # CREATE OFFENDER PROFILES
    # -----------------------------
    offender_db["OFF-1"] = {
        "name": "Marcus Reed",
        "risk": "High",
        "associates": ["Vince Carter", "Liam Stone"]
    }

    offender_db["OFF-2"] = {
        "name": "Elena Voss",
        "risk": "Medium",
        "associates": ["Kai Morgan", "Noah Blake"]
    }

    offender_db["OFF-3"] = {
        "name": "Darius King",
        "risk": "High",
        "associates": ["Marcus Reed", "Troy West"]
    }

    offender_db["OFF-4"] = {
        "name": "Sofia Grant",
        "risk": "Low",
        "associates": ["Elena Voss"]
    }

    # -----------------------------
    # ADD ALIASES (HASH TABLE DATA)
    # -----------------------------
    alias_table.set("Johnny Blaze", "OFF-1")
    alias_table.set("J.B.", "OFF-1")
    alias_table.set("Ghost", "OFF-2")
    alias_table.set("Night Fox", "OFF-2")
    alias_table.set("Shadow", "OFF-3")
    alias_table.set("D.K.", "OFF-3")
    alias_table.set("Snow", "OFF-4")
    alias_table.set("S.Grant", "OFF-4")

st.header("🧪 Test Data (Demo Mode)")

if st.button("Load Dummy Criminal Data"):
    load_dummy_data()
    st.success("Dummy data loaded into hash table!")

# =========================================================
# CREATE OFFENDER PROFILE
# =========================================================

st.header("➕ Create Offender Profile")

name = st.text_input("Legal Name")

risk = st.selectbox(
    "Risk Level",
    ["Low", "Medium", "High"]
)

associates = st.text_input(
    "Known Associates (comma separated)"
)

if st.button("Create Profile"):

    if name:

        offender_id = "OFF-" + str(len(offender_db) + 1)  # This creates a unique ID for the offender

        offender_db[offender_id] = {  # This stores the offender profile inside the database dictionary

            # Real identity data
            "name": name,
            "risk": risk,
            "associates": [  # This starts building a LIST of associates
                a.strip()
                for a in associates.split(",")  # This splits the text using commas
                if a.strip()  # This prevents empty names from being added
            ]
        }

        st.success(f"Created {offender_id}")

    else:

        st.error("Please enter a name")

# =========================================================
# ADD ALIAS
# =========================================================

st.header("🔗 Add Alias")

alias = st.text_input("Alias Name")

offender_id_input = st.text_input("Offender ID")

if st.button("Link Alias"):

    if alias and offender_id_input in offender_db:  # Checks if user typed an alias and if offender id exists

        # STORE alias → offender ID
        alias_table.set(alias, offender_id_input)  # This stores the alias inside the hash table

        st.success("Alias successfully linked")

    else:

        st.error("Invalid alias or offender ID")

# =========================================================
# RESOLVE ALIAS
# =========================================================

st.header("🔍 Resolve Alias")

search_alias = st.text_input("Enter Alias to Search")

if st.button("Resolve"):

    result = alias_table.get(search_alias)  # This searches the hash table

    if result:

        profile = offender_db.get(result)  # Gets the FULL offender profile using the offender ID

        st.success("IDENTITY FOUND")

        st.write("Offender ID:", result)
        st.write("Legal Name:", profile["name"])
        st.write("Risk Level:", profile["risk"])
        st.write(
            "Associates:",
            ", ".join(profile["associates"])
        )

    else:

        st.error("No matching identity found")

# =========================================================
# OFFENDER DATABASE VIEW
# =========================================================

st.header("📊 Offender Database")

if offender_db:  # Checks whether the database has any offenders

    for oid, data in offender_db.items():  # Loops through every offender profile

        st.write(
            f"{oid} | "
            f"{data['name']} | "
            f"Risk: {data['risk']} | "
            f"Associates: {', '.join(data['associates'])}"
        )

else:

    st.info("No offenders created yet.")

# =========================================================
# HASH TABLE DEBUG VIEW
# =========================================================

st.header("🧠 Alias Hash Table (Debug View)")

st.code(alias_table.debug_view())  # Displays the real internal hash table structure on screen

# =========================================================
# EDUCATIONAL SUMMARY
# =========================================================

st.header("📘 How the Hash Table Works")

st.code("""

"Johnny Blaze"
        ↓
HASH FUNCTION
        ↓
Index (example: 4)
        ↓
["Johnny Blaze", "OFF-1"]

If another alias lands in same index:

→ stored in same bucket list
→ this is called CHAINING

This is how collisions are handled.

""")

# Run with "cd Data-Structures-Hash-Table/Offender-Alias-Resolution-System" and then "streamlit run app.py"