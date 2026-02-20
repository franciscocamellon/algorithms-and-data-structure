def bubble_sort(nums):
    a = nums[:]
    n = len(a)

    for last in range(n - 1, 0, -1):
        for i in range(last):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
    return a


# testes
print(bubble_sort([3, 1, 2]))
print(bubble_sort([10, 9, 8, 7]))
print(bubble_sort([5]))
print(bubble_sort([]))


