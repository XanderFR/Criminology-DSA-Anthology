# ABOUT: A Trie-powered criminal alias intelligence system that performs fast prefix-based autocomplete and real-time
# suspect profile retrieval.
# Built with: Python, Streamlit

# We import Streamlit.
# Why is this code here?
# Because Streamlit lets us turn Python code into a web app.
import streamlit as st

# We import random.
# Why is this code here?
# Because we want random danger levels for our fake suspects.
import random


# We create a TrieNode class.
# Why is this code here?
# Because every trie is made from many connected nodes.
class TrieNode:

    # This function runs when a node is created.
    # Why is this code here?
    # Because every node needs its own storage.
    def __init__(self):

        # This dictionary stores the next possible letters.
        # Why is this code here?
        # Because tries branch out letter by letter.
        self.children = {}

        # This tells us if a full alias ends here.
        # Why is this code here?
        # Because some paths are complete aliases.
        self.is_end_of_word = False

        # This stores suspect information.
        # Why is this code here?
        # Because we want to attach profiles to aliases.
        self.profile = None


# We create the Trie class.
# Why is this code here?
# Because this class controls the whole search tree.
class Trie:

    # This runs when the trie is created.
    # Why is this code here?
    # Because every trie needs a starting root node.
    def __init__(self):

        # Create the root node.
        # Why is this code here?
        # Because all words start from the root.
        self.root = TrieNode()

    # This function inserts aliases into the trie.
    # Why is this code here?
    # Because the trie needs data to search through.
    def insert(self, word, profile):

        # Start from the root.
        # Why is this code here?
        # Because all trie paths begin there.
        node = self.root

        # Go through every letter.
        # Why is this code here?
        # Because tries store words letter by letter.
        for char in word.lower():

            # Check if this path already exists.
            # Why is this code here?
            # Because we only create new branches when needed.
            if char not in node.children:

                # Create a new node.
                # Why is this code here?
                # Because the branch does not exist yet.
                node.children[char] = TrieNode()

            # Move deeper into the trie.
            # Why is this code here?
            # Because we continue building the alias.
            node = node.children[char]

        # Mark this as a complete alias.
        # Why is this code here?
        # Because now the trie knows the alias ends here.
        node.is_end_of_word = True

        # Save the suspect profile.
        # Why is this code here?
        # Because we want to retrieve suspect information later.
        node.profile = profile

    # This function finds matching aliases.
    # Why is this code here?
    # Because autocomplete is one of the trie’s superpowers.
    def autocomplete(self, prefix):

        # Start from the root.
        # Why is this code here?
        # Because all searches begin there.
        node = self.root

        # Go through every letter in the search text.
        # Why is this code here?
        # Because we follow the path letter by letter.
        for char in prefix.lower():

            # Check if the path exists.
            # Why is this code here?
            # Because missing paths mean no matches.
            if char not in node.children:

                # Return empty results.
                # Why is this code here?
                # Because nothing was found.
                return []

            # Move deeper into the trie.
            # Why is this code here?
            # Because we continue searching.
            node = node.children[char]

        # Make an empty results list.
        # Why is this code here?
        # Because we need somewhere to store matches.
        results = []

        # Start searching deeper.
        # Why is this code here?
        # Because all matching aliases are below this node.
        self._dfs(node, prefix.lower(), results)

        # Return all matches.
        # Why is this code here?
        # Because the search is finished.
        return results

    # DFS means Depth-First Search.
    # Why is this code here?
    # Because it explores every branch below a node.
    def _dfs(self, node, prefix, results):

        # Check if this node ends an alias.
        # Why is this code here?
        # Because complete aliases should be saved.
        if node.is_end_of_word:

            # Add the alias and profile to results.
            # Why is this code here?
            # Because we found a valid suspect alias.
            results.append((prefix, node.profile))

        # Go through all child branches.
        # Why is this code here?
        # Because more aliases may continue deeper.
        for char, child_node in node.children.items():

            # Continue searching recursively.
            # Why is this code here?
            # Because DFS explores all paths.
            self._dfs(child_node, prefix + char, results)


# We create a fake suspect database.
# Why is this code here?
# Because the app needs information to display.
suspects = [
    {
        "alias": "Ghost",
        "real_name": "Marcus Rivera",
        "crime": "Cyber Fraud"
    },
    {
        "alias": "Shadow",
        "real_name": "Elena Cruz",
        "crime": "Money Laundering"
    },
    {
        "alias": "Viper",
        "real_name": "Darnell Hayes",
        "crime": "Weapons Trafficking"
    },
    {
        "alias": "NightFox",
        "real_name": "Sarah Bennett",
        "crime": "Identity Theft"
    },
    {
        "alias": "Phantom",
        "real_name": "Jamal Carter",
        "crime": "Drug Distribution"
    },
    {
        "alias": "Ghostface",
        "real_name": "Andre Lewis",
        "crime": "Robbery"
    },
    {
        "alias": "GhostRider",
        "real_name": "Luis Vega",
        "crime": "Vehicle Theft"
    }
]


# Create the trie.
# Why is this code here?
# Because we need a trie object to store aliases.
trie = Trie()

# Insert all suspect aliases into the trie.
# Why is this code here?
# Because we want searchable autocomplete data.
for suspect in suspects:

    # Insert alias and profile.
    # Why is this code here?
    # Because the trie stores both the word and suspect info.
    trie.insert(suspect["alias"], suspect)

st.set_page_config(
    page_title="Criminal Alias Intelligence System"
)

# Set the Streamlit page title.
# Why is this code here?
# Because every app should have a title.
st.title("🕵️ Criminal Alias Intelligence System")

# Add a description.
# Why is this code here?
# Because users should understand the app purpose.
st.write(
    "Search criminal aliases using a trie-powered intelligence system."
)

# Add a section title.
# Why is this code here?
# Because users should quickly understand how to use the app.
st.markdown("## 📘 How To Use This System")

# Add instructions for the user.
# Why is this code here?
# Because instructions make the app easier to understand.
st.write(
    """
1. Type the beginning of a criminal alias into the search box.

2. The Trie data structure searches letter-by-letter through all stored aliases.

3. Matching aliases instantly appear below the search bar.

4. Each result displays:
   - Alias
   - Real Name
   - Known Crime
   - Threat Level

5. Try prefixes like:
   - gh
   - sha
   - vip
   - ph

The autocomplete system is powered entirely by a custom-built Trie.
"""
)

# Add a divider.
# Why is this code here?
# Because visual spacing improves readability.
st.markdown("---")

# Create a search input box.
# Why is this code here?
# Because users need a place to type aliases.
search_text = st.text_input("Enter Alias Prefix")

# Check if the user typed something.
# Why is this code here?
# Because we only search when text exists.
if search_text:

    # Find autocomplete matches.
    # Why is this code here?
    # Because we want matching aliases.
    matches = trie.autocomplete(search_text)

    # Check if matches exist.
    # Why is this code here?
    # Because we display results differently if none are found.
    if matches:

        # Show a success message.
        # Why is this code here?
        # Because it tells users matches were found.
        st.success(f"Found {len(matches)} matching aliases")

        # Loop through all matches.
        # Why is this code here?
        # Because we want to display every suspect.
        for alias, profile in matches:

            # Create a colored danger level.
            # Why is this code here?
            # Because it makes the app feel more realistic.
            danger_level = random.choice(
                ["Low", "Medium", "High"]
            )

            # Create a card container.
            # Why is this code here?
            # Because containers organize information visually.
            with st.container():

                # Add a divider line.
                # Why is this code here?
                # Because it separates suspect cards.
                st.markdown("---")

                # Show alias name.
                # Why is this code here?
                # Because aliases are the main search result.
                st.subheader(f"Alias: {alias}")

                # Show real name.
                # Why is this code here?
                # Because investigators need identity information.
                st.write(
                    f"**Real Name:** {profile['real_name']}"
                )

                # Show crime type.
                # Why is this code here?
                # Because users need crime details.
                st.write(
                    f"**Known Crime:** {profile['crime']}"
                )

                # Show danger level.
                # Why is this code here?
                # Because it adds visual intelligence data.
                st.write(
                    f"**Threat Level:** {danger_level}"
                )

    else:

        # Show warning if nothing was found.
        # Why is this code here?
        # Because users should know there were no matches.
        st.warning("No matching aliases found.")

# Add a sidebar title.
# Why is this code here?
# Because sidebars help organize extra information.
st.sidebar.title("System Information")

# Add sidebar explanation.
# Why is this code here?
# Because users may want to understand the app.
st.sidebar.write(
    """
This app demonstrates how a Trie data structure can power:

- Fast prefix searching
- Alias autocomplete
- Criminal intelligence lookup
- Recursive DFS traversal

The trie stores aliases letter-by-letter for extremely fast retrieval.
"""
)

# Add sample aliases.
# Why is this code here?
# Because users may want ideas to test.
st.sidebar.write("### Sample Searches")

# Display example prefixes.
# Why is this code here?
# Because examples help users interact with the app.
st.sidebar.write(
    """
- gh
- sha
- vip
- ph
- ni
"""
)

# Run with "cd Data-Structures-Trie/Criminal-Alias-Intelligence-System" and then "streamlit run app.py"