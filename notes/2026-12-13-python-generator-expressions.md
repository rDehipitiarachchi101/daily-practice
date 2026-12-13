# Generator expressions in Python

**Date:** 2026-12-13

A **generator expression** looks like a list comprehension with round brackets instead of square ones. It doesn't build a list. It hands out one value at a time, as it's asked for, so it uses O(1) extra memory.

```python
squares_list = [x * x for x in range(5)]   # list: all 5 values stored at once
squares_gen  = (x * x for x in range(5))   # generator: makes each value when needed
```

Passed straight into a function, you can drop the extra brackets:

```python
tothours = sum(math.ceil(p / mid) for p in piles)   # no list of hours is ever built
```

**Good with functions that read values one by one:**

```python
sum(x for x in nums if x > 0)            # total of the positives
max(len(w) for w in words)               # longest word length
any(c.isdigit() for c in s)              # stops at the first digit it finds
all(a <= b for a, b in zip(nums, nums[1:]))   # is it sorted? stops at the first no
```

- `any` and `all` stop early, so with a generator the rest of the values are never even computed.
- **One pass only:** once a generator has been read through, it's empty. Looping over it again gives nothing. Use a list if you need the values twice.
- No indexing or `len()`: `gen[0]` fails. Use a list for that.
- Same speed as a list comprehension in big-O terms; the win is memory, which matters for big inputs.

Used in: [875. Koko Eating Bananas](../leetcode/0875-Koko-Eating-Bananas.py) (`sum(math.ceil(p / mid) for p in piles)`)
