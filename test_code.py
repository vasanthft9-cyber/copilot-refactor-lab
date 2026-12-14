import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1], [1]),
        ([], []),
        ([2, 2, 1, 2, 1], [1, 1, 2, 2, 2]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
    ],
)
def test_bubble_sort(items, expected):
    original_id = id(items)

    result = bubble_sort(items)

    assert result == expected
    assert id(result) == original_id


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-2, -1, 1, 2], 10),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_an_iterable():
    numbers = (number for number in range(4))

    assert sum_of_squares(numbers) == 14
    