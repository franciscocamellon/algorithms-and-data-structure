# -*- coding: utf-8 -*-


class HashtableStructure(object):

    @staticmethod
    def build(items):
        table = {}
        for index, item in enumerate(items, start=1):
            table[index] = item
        return table

    @staticmethod
    def get_item(table, position):
        return table.get(position)

    @staticmethod
    def add_item(table, item):
        table[len(table) + 1] = item
        return table

    @staticmethod
    def remove_item(table):
        if table:
            del table[len(table)]
        return table
