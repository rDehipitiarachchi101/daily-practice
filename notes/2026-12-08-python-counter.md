# Counter in Python

**Date:** 2026-12-08

`Counter` from the `collections` module counts how many times each item appears. It's a dictionary where the keys are the items and the values are their counts.

```python
from collections import Counter

letters = Counter("banana")
letters["a"]            # 3
letters["z"]            # 0, no KeyError
letters.most_common(1)  # [('a', 3)]
```

A missing key returns 0 instead of raising an error, so you don't have to check that a key exists before comparing counts. In Ransom Note, that means the `key not in magDupe` check can go:

```python
for key in ransom:
    if ransom[key] > magDupe[key]:  # a missing letter counts as 0
        return False
return True
```

- Looking up a missing key doesn't add it to the Counter (a `defaultdict` would add it).
- Two Counters are equal if their counts match, so `Counter(s) == Counter(t)` checks for an anagram.
- `Counter(a) - Counter(b)` keeps only what's left over in `a`, so Ransom Note can be one line: `return not (Counter(ransomNote) - Counter(magazine))`.
- Building one takes O(n) time, and O(k) space for k different items.

Used in: [383. Ransom Note](../leetcode/0383-Ransom-Note.py)
