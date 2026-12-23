# Print debugging

**Date:** 2026-12-23

Print debugging means printing what the code is really doing and comparing it with what I expected. For most bugs it's the best place to start: it works in every language, needs no setup, and works on LeetCode, where print output shows up under each test case.

Brian Kernighan made the same point in *Unix for Beginners*: think carefully first, then put a few prints in the right places. The thinking matters as much as the printing.

## How to do it

1. Find the smallest input that fails.
2. Say what each variable should be at each step.
3. Print the state where it could first go wrong.
4. Find the first line of output that doesn't match. The bug is at or just before it.
5. Fix it, run it again, and delete the prints.

## Example: my LRU Cache bug

My `put` didn't move a key to the back when it only changed the value. Printing the order after each call shows it:

```python
from collections import OrderedDict

cache = OrderedDict()

def put(key, value):
    cache[key] = value
    print(f"put {key=} {value=} order={list(cache)}")

put(1, 1)   # put key=1 value=1 order=[1]
put(2, 2)   # put key=2 value=2 order=[1, 2]
put(1, 10)  # put key=1 value=10 order=[1, 2]  <- expected [2, 1]
```

The third line is the first wrong one, so the problem is how `put` handles an existing key. The fix is `cache.move_to_end(key)`.

## Tips

- `print(f"{left=} {right=}")` prints the names and the values.
- `print(repr(s))` shows hidden spaces and newlines.
- Print at the start of a loop or function, and label each print so the lines can be told apart.
- Print a copy of a list if you save it for later, since the original can change: `history.append(path[:])`.
- Too much output? Print only when something looks wrong: `if left > right: print(...)`.
- Remove prints before submitting. Printing inside a big loop can cause a timeout.

## When something else is better

- **Lots of variables, or not sure what to print:** a debugger. `breakpoint()` pauses Python so you can look at anything.
- **Slow code:** a profiler, such as `python -m cProfile -s cumtime file.py`.
- **Memory bugs in C:** AddressSanitizer (`clang -fsanitize=address -g`).
- **Code running on a server:** logging, which is printing with levels and timestamps that stays in the code.

Related: [146. LRU Cache](../leetcode/0146-LRU-Cache.py), [Debugging and Profiling, MIT Missing Semester](https://missing.csail.mit.edu/2026/debugging-profiling/)
