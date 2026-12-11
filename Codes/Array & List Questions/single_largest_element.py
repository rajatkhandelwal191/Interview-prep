def single_largest_element(arr: list[int]) -> int | float | None:
    first = float("-inf")
    
    for num in arr:
        if num > first:
            first = num
             
    return first


print(single_largest_element([1,6,8,0,5]))
        

