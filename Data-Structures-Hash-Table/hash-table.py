class HashTable:
    def __init__(self, size):
        self.size = size
        self.data = [None] * self.size  # [None, None, None, None, ...]

    def _hash(self, key):  # Turn a 'key' word into a single number index for the Hash Table | Produces the address for the 'value'
        hashValue = 0  # FIX: avoid overriding Python's built-in hash()
        for i in range(len(key)):  # For loop that goes from 0 to numerical length of key
            hashValue = (hashValue + ord(key[i]) * (i + 1)) % self.size
            # ord(key[i]) => number version of a specific character at a given index
            # (i + 1) prevents the first character from contributing 0 to the final address
            # Produces a number that fits within the Hash Table index / size boundaries

        return hashValue  # Returns a single number

    def set(self, key, value):
        address = self._hash(key)  # Produce the address / index of the home for the future key/value pair

        if not self.data[address]:
            # Check if the location in the Hash Table is not occupied by data
            # Check for an empty lot at the given index / address | If no data is there

            self.data[address] = [[key, value]]
            # Array within an array
            # Inner array holds key/value pair
            # Outer array is for holding other key/value pairs at the same index / memory location

        else:  # If data is already at the location

            # FIX: search existing key/value pairs at same address before adding new one
            for keyValuePair in range(len(self.data[address])):

                # If key already exists at memory location
                if self.data[address][keyValuePair][0] == key:

                    # FIX: overwrite old value instead of duplicating key
                    self.data[address][keyValuePair][1] = value
                    return

            # If no matching key exists at memory location
            self.data[address].append([key, value])
            # Add key/value pair data as an extension
            # Add a small array to the bigger array already there

    def get(self, key):
        address = self._hash(key)  # Turn the key into the address where it should be on the Hash Table

        if self.data[address]:  # If the address location is full of data

            for keyValuePair in range(len(self.data[address])):
                # For loop that goes through all key/value pair units at the given location

                if self.data[address][keyValuePair][0] == key:
                    # If the first element (key) of the key/value pair at the given
                    # Hash Table memory address matches the key we're searching for

                    return self.data[address][keyValuePair][1]
                    # Return the pair's second element (value)

        return None  # Return None if key doesn't exist

    def remove(self, key):
        address = self._hash(key)  # Turn key into the address where it should exist in the Hash Table

        if self.data[address]:  # If memory lot contains data

            for keyValuePair in range(len(self.data[address])):
                # Go through all key/value pair units at the memory lot

                if self.data[address][keyValuePair][0] == key:
                    # If key matches key we're trying to remove

                    removedPair = self.data[address].pop(keyValuePair)
                    # FIX: remove matching key/value pair from memory lot

                    if len(self.data[address]) == 0:
                        # FIX: if no more data units remain on lot

                        self.data[address] = None
                        # Reset memory lot back to empty

                    return removedPair

        return None  # Return None if key does not exist

    def allKeys(self):
        keysArray = []  # To store all Hash Table keys

        for address in range(self.size):  # Go through all the lots in the Hash Table

            if self.data[address]:  # If a data lot is filled

                for keyValuePair in range(len(self.data[address])):
                    # FIX: same logic works whether one or many key/value pairs exist at lot

                    keysArray.append(self.data[address][keyValuePair][0])
                    # Get key from key/value pair on the given memory lot

        return keysArray

    def allValues(self):
        valuesArray = []  # To store all Hash Table values

        for address in range(self.size):  # Go through all the lots in the Hash Table

            if self.data[address]:  # If a data lot is filled

                for keyValuePair in range(len(self.data[address])):
                    # FIX: same logic works whether one or many key/value pairs exist at lot

                    valuesArray.append(self.data[address][keyValuePair][1])
                    # Get value from key/value pair on the given memory lot

        return valuesArray

    def printTable(self):  # FIX: separate display functionality from insertion logic
        print(self.data)


newHT = HashTable(10)

newHT.set('Sony', 'PlayStation')
newHT.set('Microsoft', 'XBox')
newHT.set('Nintendo', 'Switch')

# FIX: duplicate key now updates existing value instead of creating duplicate key entry
newHT.set('Sony', 'PS5')

newHT.printTable()

print(f"Sony => {newHT.get('Sony')}")
print(f"Keys: {newHT.allKeys()}")
print(f"Values: {newHT.allValues()}")

print(newHT.remove('Microsoft'))

newHT.printTable()