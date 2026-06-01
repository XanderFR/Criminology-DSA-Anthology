def bubbleSort(array):
    # Outer loop to go through array n times
    for n in range(len(array) - 1, 0, -1):  # Outer loop decreases unsorted portion of array

        swapped = False  # Track whether a swap happened during this pass

        # Every loop iteration leaves the larger values on the right side of the array alone

        # Inner loop to compare adjacent elements
        for i in range(n):

            if array[i] > array[i + 1]:  # If a number in the array is larger than a number on its right side

                array[i], array[i + 1] = array[i + 1], array[i]  # Switch the numbers | Left becomes right and right becomes left

                swapped = True  # A swap happened, so array may still be unsorted

        if not swapped:  # If no swaps happened, array is already sorted
            break