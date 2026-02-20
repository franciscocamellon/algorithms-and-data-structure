def bubble_sort_bidirecional(a):
    left = 0
    right = len(a) - 1
    swapped = True

    while swapped:
        swapped = False

        # esquerda -> direita
        for i in range(left, right):
            if a[i] > a[i+1]:
                a[i], a[i+1] = a[i+1], a[i]
                swapped = True

        right -= 1
        if not swapped:
            break

        swapped = False

        # direita -> esquerda
        for i in range(right, left, -1):
            if a[i-1] > a[i]:
                a[i-1], a[i] = a[i], a[i-1]
                swapped = True

        left += 1

    return a




