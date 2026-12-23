# The collections module in Python

**Date:** 2026-12-23

`collections` has ready-made versions of structures that are slow or annoying to write by hand. Knowing which one fits can be most of the problem.

| Need | Use |
|---|---|
| Count things | `Counter` |
| Group things without checking if the key exists | `defaultdict` |
| Add or remove at both ends (queues, BFS, sliding windows) | `deque` |
| Keep keys in order of use | `OrderedDict` |
| A tuple with named fields | `namedtuple` |

## defaultdict

A missing key gets a starting value instead of a KeyError.

```python
from collections import defaultdict

groups = defaultdict(list)
for word in ["eat", "tea", "bat"]:
    groups[word[-1]].append(word)
# {'t': ['eat', 'bat'], 'a': ['tea']}
```

`defaultdict(int)` starts at 0, `defaultdict(set)` at an empty set. Just reading `groups["z"]` adds the key, so use `"z" in groups` to check.

## deque

A double-ended queue. Both ends are O(1), while `list.pop(0)` is O(n) because everything shifts over.

```python
from collections import deque

q = deque([1, 2, 3])
q.append(4)       # back
q.appendleft(0)   # front
q.popleft()       # 0
q.pop()           # 4
```

`deque(maxlen=3)` drops the oldest item when a fourth is added. Indexing into the middle is O(n), so use a list for that.

## Counter

```python
from collections import Counter

Counter("banana").most_common(1)  # [('a', 3)]
```

A missing key counts as 0 and isn't added. More in [Counter in Python](2026-12-08-python-counter.md).

## OrderedDict

```python
from collections import OrderedDict

d = OrderedDict(a=1, b=2)
d.move_to_end("a")     # order: b, a
d.popitem(last=False)  # ('b', 2)
```

More in [OrderedDict in Python](2026-12-23-python-ordereddict.md).

## namedtuple

```python
from collections import namedtuple

Point = namedtuple("Point", ["row", "col"])
p = Point(2, 5)
p.row  # 2, same as p[0]
```

It works anywhere a tuple does, including as a dictionary key or in a set.

## Not in collections, but close

`heapq` is its own module: a min-heap on a plain list, for "smallest k" and "always take the smallest next" problems.
