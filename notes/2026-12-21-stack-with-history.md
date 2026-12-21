# Keeping history on a stack

**Date:** 2026-12-21

If a stack has to answer a question about everything in it (the min, the max, a running total), store the answer **next to each item** when you push it. Popping an item then brings back the older answer on its own.

```
push 5  ->  (5, min 5)
push 7  ->  (7, min 5)
push 3  ->  (3, min 3)
pop     ->  top is (7, min 5), so the min is 5 again
```

**Why one `current_min` variable isn't enough:** once the min is popped, you've lost the one before it and have to search the whole stack again.

**Why not call `min(stack)`:** it looks at every item, so each call is O(n). With many calls, that times out. Comparing two values on push is O(1).

**Python:** negative indexes count from the end, so `stack[-1]` is the top and `stack[-1][1]` is the second part of the top pair. On an empty list, `stack[-1]` raises an `IndexError`, so check `if not stack` first.

Used in: [155. Min Stack](../leetcode/0155-Min-Stack.py)
