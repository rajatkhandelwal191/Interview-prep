def move_zeros(arr: list[int]) -> list[int]:
    # Two-pointer approach: insert_pos tracks where the next non-zero element should go
    insert_pos = 0

    for i in range(len(arr)):
        if arr[i] != 0:
            # Swap current non-zero element with the element at insert_pos
            arr[insert_pos], arr[i] = arr[i], arr[insert_pos]
            insert_pos += 1
           

    return arr
    # Time Complexity: O(n) -> Single pass through the array of length n.
    # Space Complexity: O(1) -> Modifies the list in-place with no extra array allocated.


print(move_zeros([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]
 # if the array is like [0, 2, 1, 0, 4] , so output would be [2, 1, 4, 0, 0]