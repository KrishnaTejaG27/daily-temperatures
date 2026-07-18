# Daily Temperatures

Solution for the Blind 75 **Daily Temperatures** problem.

## Problem

Given a list of daily temperatures, return an array where each element represents the number of days until a warmer temperature. If there is no future warmer day, return `0`.

### Example

Input:

```text
[73,74,75,71,69,72,76,73]
```

Output:

```text
[1,1,4,2,1,1,0,0]
```

---

## Approach

This solution uses a **monotonic decreasing stack**.

- Store indices of temperatures in the stack.
- When a warmer temperature is found, pop indices until the stack is valid again.
- Calculate the waiting days using the index difference.

Each index is pushed and popped at most once, giving an efficient linear-time solution.

---

## Complexity Analysis

**Time Complexity:** `O(n)`

**Space Complexity:** `O(n)`

---

## Files

```text
solution.py       -> Monotonic stack implementation
test_solution.py  -> Test cases
README.md         -> Problem explanation
```

---

## How to Run

```bash
python3 solution.py
```

Run tests:

```
python3 test_solution.py
```

---

## Status

✅ Completed
