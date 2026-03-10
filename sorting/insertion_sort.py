# -*- coding: utf-8 -*-


class InsertionSort(object):

    @staticmethod
    def insertion_sort(items: list[str]) -> list[str]:
        total_items = len(items)

        for i in range(1, total_items):
            j = i

            while j > 0 and items[j] < items[j - 1]:
                items[j], items[j - 1] = items[j - 1], items[j]
                j -= 1

        return items

    @staticmethod
    def insertion_sort_optimized(items: list[str]) -> list[str]:

        for i in range(1, len(items)):
            chave = items[i]
            j = i - 1

            while j >= 0 and items[j] > chave:
                items[j + 1] = items[j]
                j -= 1

            items[j + 1] = chave

        return items

    @staticmethod
    def insertion_sort_with_metrics(items: list[str]) -> tuple[list[str], int, int]:
        comparisons = 0
        swaps = 0

        for i in range(1, len(items)):
            j = i

            while j > 0:
                comparisons += 1
                if items[j] < items[j - 1]:
                    items[j], items[j - 1] = items[j - 1], items[j]
                    swaps += 1
                    j -= 1
                else:
                    break

        return items, comparisons, swaps

