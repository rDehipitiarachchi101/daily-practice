# OrderedDict in Python

**Date:** 2026-12-23

`OrderedDict` from the `collections` module is a dictionary that can also move a key to either end and remove from either end, both in O(1).

```python
from collections import OrderedDict

d = OrderedDict()
d["a"] = 1
d["b"] = 2
d["c"] = 3           # order: a, b, c

d.move_to_end("a")   # order: b, c, a
d.popitem(last=False)  # removes the front: ('b', 2)
d.popitem()            # removes the back:  ('a', 1)
```

The part that caught me: giving an existing key a new value does not move it.

```python
d = OrderedDict(a=1, b=2)
d["a"] = 99          # order is still a, b
d.move_to_end("a")   # now b, a
```

In LRU Cache, the front is the least recently used key and the back is the most recent. So `get` and `put` both need `move_to_end`, even when `put` only changes a value.

- `move_to_end(key, last=False)` moves a key to the front instead.
- `move_to_end` raises a KeyError if the key isn't there, so check first.
- A plain `dict` also remembers insertion order (Python 3.7+), but it has no `move_to_end`, and its `popitem()` only removes the back.
- `len(d)` is O(1), so a separate size counter isn't needed.
- Underneath, it works like a hash map plus a doubly linked list: the map finds a key, and the list keeps the order.

Used in: [146. LRU Cache](../leetcode/0146-LRU-Cache.py)
