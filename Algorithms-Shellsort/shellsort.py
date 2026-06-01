def shellSort(array):
    # Find out how many numbers are in the list
    n = len(array)

    # We start by comparing numbers that are far apart
    # Example: if the list has 10 items, gap starts at 5
    gap = n // 2

    # Keep sorting until the gap becomes 0
    while gap > 0:
        print(f"========== GAP = {gap} ==========")

        # This loop goes through the list starting at "gap"
        # because we compare items that are "gap" spaces apart
        for index in range(gap, n):

            # currentIndex keeps track of the position we are checking
            currentIndex = index

            print(f"Index = {index}")
            print(f"BEFORE WHILE LOOP: {array}")

            # Keep moving backward through the list while:
            # 1. We are still inside the list
            # 2. The left number is bigger than the right number
            #
            # If the left number is bigger, they are in the wrong order,
            # so we swap them.
            while (
                currentIndex >= gap
                and array[currentIndex - gap] > array[currentIndex]
            ):

                print(
                    f"while currentIndex={currentIndex} >= gap={gap} "
                    f"and array[currentIndex - gap]={array[currentIndex - gap]} "
                    f"> array[currentIndex]={array[currentIndex]}"
                )

                print(
                    f"Switching {array[currentIndex]} "
                    f"with {array[currentIndex - gap]}"
                )

                # Swap the two numbers
                # Example:
                # [9, 2] becomes [2, 9]
                array[currentIndex], array[currentIndex - gap] = (
                    array[currentIndex - gap],
                    array[currentIndex],
                )

                # Move backward by "gap" spaces
                # so we can continue checking earlier numbers
                currentIndex -= gap

            print(f"AFTER WHILE LOOP:  {array}")
            print()

        # Make the gap smaller each round
        # This slowly changes the sort from:
        # "far apart comparisons"
        # to
        # "next-door comparisons"
        #
        # Eventually gap becomes 1,
        # which acts like a normal insertion sort.
        gap //= 2


# TEST 1
array = [3, 6, 1, 9, 2]

print(f"Array before sorting: {array}")
print()

shellSort(array)

print(f"Array after sorting: {array}")
print()


# TEST 2
array = [12, 11, 13, 5, 6]

print(f"Array before sorting: {array}")
print()

shellSort(array)

print(f"Array after sorting: {array}")