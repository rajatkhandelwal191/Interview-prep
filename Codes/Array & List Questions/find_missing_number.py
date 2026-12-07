def find_missing_number(arr: list[int]) -> int:
    # For n elements taken from 1 to n+1, total count including missing number is N = len(arr) + 1
    n = len(arr) + 1

    # Gauss's formula for sum of first N natural numbers minus actual sum gives missing number
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)

    return expected_sum - actual_sum
    # Time Complexity: O(n) -> sum(arr) traverses the n elements once.
    # Space Complexity: O(1) -> Uses constant memory for arithmetic variables.


print(find_missing_number([1, 2, 4, 5]))  # 3
