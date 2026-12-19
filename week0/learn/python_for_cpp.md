# Python for C++ people 🐍

You already know how to program, and Python just writes it differently. Here's the 90% you need.

| C++ | Python |
|---|---|
| `int x = 5;` | `x = 5` (no types, no semicolons) |
| `{ ... }` blocks | indentation (4 spaces) is the block |
| `for (int i = 0; i < n; i++)` | `for i in range(n):` |
| `vector<int> v = {1, 2, 3};` | `v = [1, 2, 3]` |
| `v.push_back(4);` | `v.append(4)` |
| `v.size()` | `len(v)` |
| `map<string, int> m;` | `m = {}` (a dict) |
| `m["a"] = 1;` | `m["a"] = 1` |
| `if (a && b \|\| !c)` | `if a and b or not c:` |
| `cout << x << endl;` | `print(x)` |
| `int f(int a) { return a * 2; }` | `def f(a): return a * 2` |
| `x / 2` with ints gives an int | `x / 2` gives a float; use `x // 2` for integer division |

```python
def average(numbers):
    """Return the mean of a list of numbers."""
    return sum(numbers) / len(numbers)

prices = [100, 102, 101]
print(f"Average price: {average(prices):.2f}")   # f-strings format output
```

**NumPy** is how Python does fast maths on whole arrays at once:
```python
import numpy as np
a = np.array([1, 2, 3])
print(a * 2)          # [2 4 6], with no loop needed
print(a.cumsum())     # [1 3 6], a running total
```
