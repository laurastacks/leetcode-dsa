import pytest

from solutions.math_geometry.p0009_palindrome_number import Solution


@pytest.mark.parametrize(
    ("x", "expected"),
    [
        (121, True),
        (-121, False),
        (10, False),
        (0, True),
        (7, True),
        (1221, True),
    ],
)
def test_is_palindrome(x: int, expected: bool) -> None:
    assert Solution().isPalindrome(x) is expected
