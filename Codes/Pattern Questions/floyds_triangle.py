# Pattern for n = 4:
# 1
# 2 3
# 4 5 6
# 7 8 9 10


def print_floyds_triangle(n: int) -> None:
    # Maintain a running counter that increments continuously across all rows
    num = 1
    for row in range(1, n + 1):
        row_values = []
        for _ in range(row):
            row_values.append(str(num))
            num += 1
        print(" ".join(row_values))
    # Time Complexity: O(n^2) -> Inner loop executes 1 + 2 + ... + n = n(n+1)/2 times.
    # Space Complexity: O(n) -> row_values list holds at most n strings at a time.


print_floyds_triangle(4)