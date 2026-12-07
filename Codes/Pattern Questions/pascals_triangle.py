# Pattern for n = 5:
#     1
#    1 1
#   1 2 1
#  1 3 3 1
# 1 4 6 4 1


def print_pascals_triangle(n: int) -> None:
    # Each row starts and ends with 1; inner values are sum of two elements directly above
    prev_row = []

    for row in range(n):
        current_row = [1] * (row + 1)
        for col in range(1, row):
            current_row[col] = prev_row[col - 1] + prev_row[col]

        # Center-align numbers with leading spaces
        spaces = " " * (n - row - 1)
        print(spaces + " ".join(map(str, current_row)))
        prev_row = current_row
    # Time Complexity: O(n^2) -> Computes n(n+1)/2 total elements across all rows.
    # Space Complexity: O(n) -> Only stores prev_row and current_row of length at most n.


print_pascals_triangle(5)