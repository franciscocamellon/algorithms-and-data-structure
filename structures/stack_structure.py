# -*- coding: utf-8 -*-


class StackStructure:

    @staticmethod
    def build(items):
        stack = []
        for item in items:
            stack.append(item)
        return stack

    @staticmethod
    def get_item(stack, position):
        if 1 <= position <= len(stack):
            return stack[position - 1]
        return None

    @staticmethod
    def add_item(stack, item):
        stack.append(item)
        return stack

    @staticmethod
    def remove_item(stack):
        if stack:
            stack.pop()
        return stack
