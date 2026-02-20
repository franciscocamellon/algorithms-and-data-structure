def bubble_sort_strings(words):
    a = words[:]
    n = len(a)

    for last in range(n - 1, 0, -1):
        for i in range(last):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
    return a


# testes
print(bubble_sort_strings(["uva", "banana", "abacate"]))
print(bubble_sort_strings(["Ana", "ana", "bruno"]))



