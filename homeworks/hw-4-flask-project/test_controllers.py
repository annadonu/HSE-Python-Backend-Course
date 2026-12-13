from typing import Optional

import pytest

from controllers import operation


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (5, -4, 1),
        (7, 8, 15),
        (0, 0, 0),
        (-3, -8, -11),
    ],
)
def test_operation(a: int, b: int, expected: int) -> None:
    received = operation(a, b)

    assert received == expected


@pytest.mark.parametrize(
    "a, b",
    [
        (None, 2),
        (1, None),
        (None, None),
    ],
)
def test_operation_with_none(
    a: Optional[int],
    b: Optional[int],
) -> None:
    received = operation(a, b)

    assert received is None