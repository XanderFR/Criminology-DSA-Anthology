# We make a class called TrieNode.
# Why is this code here?
# Because every trie is built from many tiny nodes connected together,
# kind of like rooms connected by hallways.

class TrieNode:

    # This function runs whenever we create a new node.
    # Why is this code here?
    # Because every node needs its own storage space.
    def __init__(self):

        # This dictionary stores letters that come next.
        # Why is this code here?
        # Because a trie works like a branching tree.
        # Example:
        # "a" can lead to "p"
        # "b" can lead to "a"
        self.children = {}

        # This tells us if a word ends here.
        # Why is this code here?
        # Because some paths are full words and some are not.
        # Example:
        # "app" is a word
        # but "appl" is not.
        self.is_end_of_word = False


# We now create the main Trie class.
# Why is this code here?
# Because the Trie class controls the whole word tree.

class Trie:

    # This runs when we create a trie.
    # Why is this code here?
    # Because every trie needs a starting point called the root.
    def __init__(self):

        # The root is the very first empty node.
        # Why is this code here?
        # Because every word starts growing from the root.
        self.root = TrieNode()

    # This function adds words into the trie.
    # Why is this code here?
    # Because a trie is useless unless we can store words inside it.
    def insert(self, word):

        # We start at the root node.
        # Why is this code here?
        # Because all words begin from the start of the tree.
        node = self.root

        # We go through every letter in the word.
        # Why is this code here?
        # Because tries store words one letter at a time.
        for char in word:

            # Check if the letter path already exists.
            # Why is this code here?
            # Because we only make new branches when needed.
            if char not in node.children:

                # Create a new node for this letter.
                # Why is this code here?
                # Because we need a new branch in the tree.
                node.children[char] = TrieNode()

            # Move to the next node.
            # Why is this code here?
            # Because we continue building the word letter by letter.
            node = node.children[char]

        # Mark this spot as the end of a word.
        # Why is this code here?
        # Because now the trie knows a real word finishes here.
        node.is_end_of_word = True

    # This function checks if a word exists.
    # Why is this code here?
    # Because we want to search for words quickly.
    def search(self, word):

        # Start from the root.
        # Why is this code here?
        # Because searching always begins at the start.
        node = self.root

        # Go through every letter.
        # Why is this code here?
        # Because we follow the word path letter by letter.
        for char in word:

            # If the path does not exist...
            # Why is this code here?
            # Because the word cannot exist without the correct path.
            if char not in node.children:

                # Return False.
                # Why is this code here?
                # Because the word was not found.
                return False

            # Move deeper into the trie.
            # Why is this code here?
            # Because we must continue checking the next letters.
            node = node.children[char]

        # Return whether this is a complete word.
        # Why is this code here?
        # Because some paths are only partial words.
        return node.is_end_of_word

    # This function checks prefixes.
    # Why is this code here?
    # Because tries are amazing at finding beginnings of words.
    def starts_with(self, prefix):

        # Start at the root.
        # Why is this code here?
        # Because every search begins at the start.
        node = self.root

        # Check each letter in the prefix.
        # Why is this code here?
        # Because prefixes are also stored letter by letter.
        for char in prefix:

            # If the path is missing...
            # Why is this code here?
            # Because no word can start with this prefix anymore.
            if char not in node.children:

                # Return False.
                # Why is this code here?
                # Because the prefix does not exist.
                return False

            # Move to the next node.
            # Why is this code here?
            # Because we continue following the path.
            node = node.children[char]

        # Return True.
        # Why is this code here?
        # Because the prefix exists in the trie.
        return True

    # This function finds all matching words.
    # Why is this code here?
    # Because autocomplete is one of the coolest trie features.
    def autocomplete(self, prefix):

        # Start at the root.
        # Why is this code here?
        # Because we begin searching from the start.
        node = self.root

        # Follow the prefix path.
        # Why is this code here?
        # Because we first need to reach the correct branch.
        for char in prefix:

            # If the prefix path is missing...
            # Why is this code here?
            # Because there can be no matching words.
            if char not in node.children:

                # Return an empty list.
                # Why is this code here?
                # Because no words were found.
                return []

            # Move to the next node.
            # Why is this code here?
            # Because we keep following the prefix.
            node = node.children[char]

        # Make an empty list for answers.
        # Why is this code here?
        # Because we need a place to store matching words.
        results = []

        # Start searching deeper.
        # Why is this code here?
        # Because we now collect every word below this point.
        self._dfs(node, prefix, results)

        # Return all found words.
        # Why is this code here?
        # Because the autocomplete search is finished.
        return results

    # DFS means Depth-First Search.
    # Why is this code here?
    # Because it explores every branch under a node.
    def _dfs(self, node, prefix, results):

        # If this node ends a word...
        # Why is this code here?
        # Because we found a complete word.
        if node.is_end_of_word:

            # Add the word to results.
            # Why is this code here?
            # Because we want to save matching words.
            results.append(prefix)

        # Go through every child node.
        # Why is this code here?
        # Because more words may continue from here.
        for char, child_node in node.children.items():

            # Search deeper recursively.
            # Why is this code here?
            # Because we want to explore all possible word paths.
            self._dfs(child_node, prefix + char, results)


# This only runs when we start the file directly.
# Why is this code here?
# Because it lets us test the trie.
if __name__ == "__main__":

    # Create a new trie.
    # Why is this code here?
    # Because we need an actual trie object to use.
    trie = Trie()

    # A list of words to add.
    # Why is this code here?
    # Because we want data inside our trie.
    words = ["apple", "app", "apricot", "banana", "bat", "ball"]

    # Insert every word.
    # Why is this code here?
    # Because we want to fill the trie with words.
    for word in words:
        trie.insert(word)

    # Search for a real word.
    # Why is this code here?
    # Because we want to test searching.
    print("Search 'apple':", trie.search("apple"))

    # Search for a missing word.
    # Why is this code here?
    # Because we want to see False happen too.
    print("Search 'apps':", trie.search("apps"))

    # Check if a prefix exists.
    # Why is this code here?
    # Because tries are very good at prefix searches.
    print("Starts with 'ap':", trie.starts_with("ap"))

    # Check another prefix.
    # Why is this code here?
    # Because we want another test example.
    print("Starts with 'cat':", trie.starts_with("cat"))

    # Show autocomplete results.
    # Why is this code here?
    # Because autocomplete is a main trie feature.
    print("Autocomplete 'ap':", trie.autocomplete("ap"))

    # Show more autocomplete results.
    # Why is this code here?
    # Because we want to test another branch.
    print("Autocomplete 'ba':", trie.autocomplete("ba"))