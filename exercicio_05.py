def greatest_number(arr):
    if not arr:
        return None

    greatest = arr[0]
    for x in arr[1:]:
        if x > greatest:
            greatest = x
    return greatest


