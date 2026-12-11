def roman_to_int(s: str) -> int:
    # Roman to Integer: Convert Roman numeral string (e.g. "MCMXCIV") to an integer (1994).
    # Rule: If a smaller numeral appears BEFORE a larger one (like IV = 4, IX = 9),
    # subtract it; otherwise add it.
    roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0

    for i in range(len(s)):
        # Look ahead: if current value < next value, subtract it.
        if i + 1 < len(s) and roman[s[i]] < roman[s[i + 1]]:
            total -= roman[s[i]]
        else:
            total += roman[s[i]]

    return total
    # Time Complexity: O(n) -> Single pass through the string.
    # Space Complexity: O(1) -> Fixed-size dictionary of 7 Roman symbols.


print(roman_to_int("MCMXCIV"))  # 1994
print(roman_to_int("LVIII"))    # 58
