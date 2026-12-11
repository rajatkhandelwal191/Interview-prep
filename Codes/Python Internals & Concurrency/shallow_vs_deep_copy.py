import copy

# 1. Shallow Copy vs Deep Copy
original = [[1, 2], [3, 4]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

# Mutating a nested list inside `shallow` ALSO mutates `original`
# because shallow copy only copies the outer list, not the inner lists!
shallow[0][0] = 99
print("Original after shallow edit:", original)  # [[99, 2], [3, 4]]

# `deepcopy` copies every nested level, so `original` is unaffected.
deep[1][0] = 777
print("Original after deep edit:", original)     # [[99, 2], [3, 4]]


# 2. Mutable Default Argument Trap (Classic Python Interview Question!)
# BAD: `items=[]` is created ONCE when the function is defined, not on each call.
def add_item_bad(item, items=[]):
    items.append(item)
    return items


# GOOD: Use `None` as default and create a fresh list inside the function.
def add_item_good(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


print("Bad:", add_item_bad(1), add_item_bad(2))    # [1, 2] [1, 2] (shared!)
print("Good:", add_item_good(1), add_item_good(2)) # [1] [2] (separate!)
