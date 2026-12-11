def is_valid_parentheses(s: str) -> bool:
    # Valid Parentheses (Stack): Check if every opening bracket has a matching closing bracket
    # in the correct order.
    stack = []
    # Map each closing bracket to its expected opening bracket.
    pairs = {")": "(", "}": "{", "]": "["}

    for char in s:
        if char in pairs:
            # It's a closing bracket: stack must not be empty and top must match.
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
        else:
            # It's an opening bracket: push onto the stack.
            stack.append(char)

    # Valid only if all opening brackets were matched (stack is empty).
    return len(stack) == 0
    # Time Complexity: O(n) -> Single pass through `s`.
    # Space Complexity: O(n) -> Stack holds up to n opening brackets in the worst case.


print(is_valid_parentheses("({[]})"))  # True
print(is_valid_parentheses("([)]"))    # False
