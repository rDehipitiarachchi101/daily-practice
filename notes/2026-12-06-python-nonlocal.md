# Nonlocal variables in Python

**Date:** 2026-12-06

If a variable is declared outside a nested function, you can still reassign it from inside by marking it `nonlocal`. That tells Python to look one scope out, in the enclosing function, instead of automatically creating a brand new local variable.

```python
def outer():
    count = 0

    def add():
        nonlocal count  # without this, count += 1 raises UnboundLocalError
        count += 1

    add()
    return count  # 1
```

- Only needed when reassigning (`=`, `+=`). Reading the variable, or changing a list or dict in place, works without it.
- Only works for variables in an enclosing function. Module-level variables need `global`.

Used in: [543. Diameter of Binary Tree](../leetcode/0543-Diameter-of-Binary-Tree.py)
