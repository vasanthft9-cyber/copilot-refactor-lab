"""Utility functions for sorting and numeric calculations."""


def bubble_sort(items):
    """Sort a list in ascending order using the bubble sort algorithm.

    Args:
        items: The mutable list to sort.

    Returns:
        The sorted list. The input list is sorted in place and is the same
        object returned here.
    """
    end = len(items) - 1
    while end > 0:
        last_swap = 0
        for j in range(end):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                last_swap = j
        end = last_swap
    return items


def sum_of_squares(numbers):
    """Return the sum of the squares of the values in an iterable.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each value squared.
    """
    return sum(n**2 for n in numbers)


