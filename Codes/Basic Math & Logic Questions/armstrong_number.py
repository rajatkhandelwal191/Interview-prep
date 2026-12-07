def is_armstrong(n: int) -> bool:
    if n < 0:
        return False

    # Determine number of digits (power exponent) and sum digits raised to that power
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)

    return total == n
    # Time Complexity: O(d) where d = log10(n) -> Processes each digit of n once.
    # Space Complexity: O(d) -> String conversion holds d digit characters.


print(is_armstrong(153))  # True (1^3 + 5^3 + 3^3 = 153)
print(is_armstrong(123))  # False