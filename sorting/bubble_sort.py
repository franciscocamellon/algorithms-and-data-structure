# -*- coding: utf-8 -*-


class BubbleSort(object):

    @staticmethod
    def bubble_sort(items: list[str]) -> list[str]:
        total_items = len(items)

        for i in range(total_items):
            for j in range(0, total_items - i - 1):
                if items[j] > items[j + 1]:
                    items[j], items[j + 1] = items[j + 1], items[j]

        return items

    @staticmethod
    def bubble_sort_optimized(items: list[str]) -> list[str]:
        total_items = len(items)

        for i in range(total_items):
            bubbled = False
            for j in range(0, total_items - i - 1):
                if items[j] > items[j + 1]:
                    items[j], items[j + 1] = items[j + 1], items[j]
                    bubbled = True
            if not bubbled:
                break
        return items

    @staticmethod
    def bubble_sort_with_metrics(items):

        comparisons = 0
        swaps = 0
        total_items = len(items)

        for i in range(total_items):
            for j in range(0, total_items - i - 1):

                comparisons += 1

                if items[j] > items[j + 1]:
                    items[j], items[j + 1] = items[j + 1], items[j]
                    swaps += 1

        return items, comparisons, swaps
