"""
Problem:    146. LRU Cache (https://leetcode.com/problems/lru-cache/)
Difficulty: Medium
Approach:   An OrderedDict holds the cache, with the least recently used key at the front and the most recent at the
            back. Every get or put moves its key to the back. When a new key won't fit, remove the one at the front.
            My bug: changing the value of an existing key doesn't move it, so put has to call move_to_end there too.
Time:       O(1) for each get and put
Space:      O(capacity), since the cache never holds more keys than that
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.LRUCache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.LRUCache:
            return -1
        self.LRUCache.move_to_end(key)
        return self.LRUCache.get(key)

    def put(self, key: int, value: int) -> None:
        # new key and no room, so remove the least recently used one
        if key not in self.LRUCache and self.size + 1 > self.capacity:
            self.LRUCache.popitem(last=False)
            self.size -= 1
        # existing key: updating it counts as using it
        elif key in self.LRUCache:
            self.LRUCache.move_to_end(key)
            self.size -= 1
        self.LRUCache[key] = value
        self.size += 1
