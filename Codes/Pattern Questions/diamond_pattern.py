# Pattern for n = 4 (top half = 4 rows, bottom half = 3 rows):
#    *
#   * *
#  * * *
# * * * *
#  * * *
#   * *
#    *


def print_diamond(n: int) -> None:
    # Upper half (including middle widest row): rows 1 to n
    for row in range(1, n + 1):
        print(" " * (n - row) + "* " * row)

    # Lower half (mirror image excluding middle row): rows n-1 down to 1
    for row in range(n - 1, 0, -1):
        print(" " * (n - row) + "* " * row)
    # Time Complexity: O(n^2) -> Prints 2n - 1 rows, each containing O(n) spaces and stars.
    # Space Complexity: O(n) -> Temporary row string uses O(n) memory per iteration.


print_diamond(4)