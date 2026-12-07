# Pattern for n = 5:
#     *
#    * *
#   * * *
#  * * * *
# * * * * *


def print_pyramid(n: int) -> None:
    # Row i needs (n - i) leading spaces to center-align i stars
    for row in range(1, n + 1):
        spaces = " " * (n - row)
        stars = "* " * row
        print(spaces + stars)
    # Time Complexity: O(n^2) -> Builds and prints O(n) characters for each of the n rows.
    # Space Complexity: O(n) -> Temporary spaces and stars strings occupy O(n) memory per iteration.


print_pyramid(5)