# -*- coding: utf-8 -*-

from collections import deque


class QueueStructure:

    @staticmethod
    def build(items):
        queue = deque()
        for item in items:
            queue.append(item)
        return queue

    @staticmethod
    def get_item(queue, position):
        if 1 <= position <= len(queue):
            return queue[position - 1]
        return None

    @staticmethod
    def add_item(queue, item):
        queue.append(item)
        return queue

    @staticmethod
    def remove_item(queue):
        if queue:
            queue.popleft()
        return queue
