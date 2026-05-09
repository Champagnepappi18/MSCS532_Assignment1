# MSCS 532 - Assignment 1
# Author: Mayurkumar Patel
# Description: Insertion Sort in Monotonically Decreasing Order
# Reference: Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022).
#            Introduction to Algorithms (4th ed.). MIT Press.


def insertion_sort_decreasing(arr):
    """
    Sorts a list in monotonically decreasing order using the Insertion Sort algorithm.

    Based on the Insertion Sort pseudocode presented in Chapter 2 of
    Introduction to Algorithms (Cormen et al., 2022), adapted to sort
    in decreasing rather than increasing order by reversing the comparison
    operator from > to <.

    Args:
        arr (list): A list of comparable elements to be sorted in-place.

    Returns:
        list: The same list sorted in monotonically decreasing order.

    Time Complexity:
        Best case:    O(n)     - already sorted in decreasing order
        Worst case:   O(n^2)   - sorted in increasing order (reverse of desired)
        Average case: O(n^2)
    Space Complexity:
        O(1) - sorts in-place, only a constant amount of extra space is used
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Move elements smaller than key one position to the right
        # This builds the decreasing-order sorted portion
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
