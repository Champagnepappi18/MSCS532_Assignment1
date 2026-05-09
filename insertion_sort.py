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


def run_tests():
    """Runs a suite of test cases to validate the insertion_sort_decreasing function."""

    # Test 1: General unsorted array
    arr1 = [5, 2, 9, 1, 7, 3]
    result1 = insertion_sort_decreasing(arr1)
    assert result1 == [9, 7, 5, 3, 2, 1], f"Test 1 Failed: {result1}"
    print(f"Test 1 Passed - General array:         {result1}")

    # Test 2: Already sorted in decreasing order (best case)
    arr2 = [10, 8, 6, 4, 2]
    result2 = insertion_sort_decreasing(arr2)
    assert result2 == [10, 8, 6, 4, 2], f"Test 2 Failed: {result2}"
    print(f"Test 2 Passed - Already decreasing:    {result2}")

    # Test 3: Sorted in increasing order (worst case)
    arr3 = [1, 2, 3, 4, 5]
    result3 = insertion_sort_decreasing(arr3)
    assert result3 == [5, 4, 3, 2, 1], f"Test 3 Failed: {result3}"
    print(f"Test 3 Passed - Was increasing order:  {result3}")

    # Test 4: Array with duplicate values
    arr4 = [4, 1, 4, 2, 4]
    result4 = insertion_sort_decreasing(arr4)
    assert result4 == [4, 4, 4, 2, 1], f"Test 4 Failed: {result4}"
    print(f"Test 4 Passed - With duplicates:       {result4}")

    # Test 5: Single element (edge case)
    arr5 = [42]
    result5 = insertion_sort_decreasing(arr5)
    assert result5 == [42], f"Test 5 Failed: {result5}"
    print(f"Test 5 Passed - Single element:        {result5}")

    # Test 6: Empty array (edge case)
    arr6 = []
    result6 = insertion_sort_decreasing(arr6)
    assert result6 == [], f"Test 6 Failed: {result6}"
    print(f"Test 6 Passed - Empty array:           {result6}")

    # Test 7: Negative numbers
    arr7 = [-3, -1, -7, -2, -5]
    result7 = insertion_sort_decreasing(arr7)
    assert result7 == [-1, -2, -3, -5, -7], f"Test 7 Failed: {result7}"
    print(f"Test 7 Passed - Negative numbers:      {result7}")

    print("\nAll tests passed successfully.")


if __name__ == "__main__":
    print("=" * 55)
    print("  Insertion Sort - Monotonically Decreasing Order")
    print("  MSCS 532 - Assignment 1 | Mayurkumar Patel")
    print("=" * 55)

    sample = [31, 41, 59, 26, 41, 58]
    print(f"\nOriginal array: {sample}")
    sorted_arr = insertion_sort_decreasing(sample)
    print(f"Sorted  array:  {sorted_arr}")

    print("\n--- Running Test Suite ---\n")
    run_tests()
