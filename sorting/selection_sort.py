# -*- coding: utf-8 -*-


class SelectionSort(object):

    @staticmethod
    def selection_sort(items: list[str]) -> list[str]:
        total_items = len(items)

        for i in range(total_items):
            min_index = i
            for j in range(i + 1, total_items):
                if items[j] < items[min_index]:
                    min_index = j
            items[i], items[min_index] = items[min_index], items[i]
        return items

    @staticmethod
    def selection_sort_optimized(items):
        total_items = len(items)

        for i in range(total_items):
            min_index = i

            for j in range(i + 1, total_items):
                if items[j] < items[min_index]:
                    min_index = j

            if min_index != i:
                items[i], items[min_index] = items[min_index], items[i]

        return items

    @staticmethod
    def selection_sort_with_metrics(items):

        comparisons = 0
        swaps = 0
        total_items = len(items)

        for i in range(total_items):
            min_index = i

            for j in range(i + 1, total_items):
                comparisons += 1
                if items[j] < items[min_index]:
                    min_index = j

            if min_index != i:
                items[i], items[min_index] = items[min_index], items[i]
                swaps += 1

        return items, comparisons, swaps

