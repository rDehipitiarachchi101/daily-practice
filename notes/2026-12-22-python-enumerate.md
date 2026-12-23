# enumerate in Python

**Date:** 2026-12-22

`enumerate` loops through a list and gives the index and the item together, so there's no need to keep a separate counter.

```python
fruits = ["apple", "banana", "cherry"]

for i, fruit in enumerate(fruits):
    print(i, fruit)
# 0 apple
# 1 banana
# 2 cherry
```

It does the same job as these, with less to get wrong:

```python
for i in range(len(fruits)):
    fruit = fruits[i]

i = 0
for fruit in fruits:
    i += 1  # easy to forget
```

In Insert Interval, `interval` is what gets compared and `i` marks the spot. Once the new interval is placed, `intervals[i:]` is everything that's left:

```python
for i, interval in enumerate(intervals):
    if newInterval[1] < interval[0]:
        output.append(newInterval)
        return output + intervals[i:]
```

- The index comes first, then the item.
- `enumerate(fruits, start=1)` counts from 1. Only the count changes; it still begins with the first item.
- It makes the pairs one at a time instead of building a list, so it takes O(1) extra space.
- If the index isn't needed, a plain `for fruit in fruits` is enough.

Used in: [57. Insert Interval](../leetcode/0057-Insert-Interval.py)
