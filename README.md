# Python_day_2
Welcome to my Data Science learning repository! As a developer with experience in building robust systems and applications, I am expanding my toolkit into Data Science and Analytics. This repository tracks my daily progress, starting from the foundational building blocks of Python.

# Python Collection Methods Cheat Sheet

A quick reference for the most important Python collection methods.

---

## List Methods (`list`)

```python
nums = [1, 2, 3]
```

| Method             | Purpose                |
| ------------------ | ---------------------- |
| `append(x)`        | Add one item           |
| `extend(iterable)` | Add multiple items     |
| `insert(i, x)`     | Insert at index        |
| `remove(x)`        | Remove by value        |
| `pop([i])`         | Remove and return item |
| `clear()`          | Remove all items       |
| `index(x)`         | Find index             |
| `count(x)`         | Count occurrences      |
| `sort()`           | Sort in place          |
| `reverse()`        | Reverse in place       |
| `copy()`           | Create copy            |

---

## Tuple Methods (`tuple`)

```python
data = (1, 2, 2, 3)
```

| Method     | Purpose           |
| ---------- | ----------------- |
| `count(x)` | Count occurrences |
| `index(x)` | Find index        |

---

## Dictionary Methods (`dict`)

```python
student = {"name": "Atul", "age": 21}
```

| Method         | Purpose               |
| -------------- | --------------------- |
| `get(key)`     | Get value safely      |
| `keys()`       | Get all keys          |
| `values()`     | Get all values        |
| `items()`      | Get key-value pairs   |
| `update()`     | Update dictionary     |
| `pop(key)`     | Remove key            |
| `popitem()`    | Remove last item      |
| `setdefault()` | Add key if missing    |
| `copy()`       | Create copy           |
| `clear()`      | Remove all items      |
| `fromkeys()`   | Create dict from keys |

---

## Set Methods (`set`)

```python
a = {1, 2, 3}
```

| Method                   | Purpose                            |
| ------------------------ | ---------------------------------- |
| `add(x)`                 | Add element                        |
| `remove(x)`              | Remove element                     |
| `discard(x)`             | Remove if exists                   |
| `pop()`                  | Remove arbitrary element           |
| `clear()`                | Remove all elements                |
| `copy()`                 | Create copy                        |
| `union()`                | Combine sets                       |
| `intersection()`         | Common elements                    |
| `difference()`           | Elements only in first set         |
| `symmetric_difference()` | Non-common elements                |
| `update()`               | Add elements from another iterable |
| `issubset()`             | Check subset                       |
| `issuperset()`           | Check superset                     |
| `isdisjoint()`           | Check no common elements           |

---

## Collection Comparison

| Type       | Ordered | Mutable | Duplicates |
| ---------- | ------- | ------- | ---------- |
| List       | Yes     | Yes     | Yes        |
| Tuple      | Yes     | No      | Yes        |
| Set        | No      | Yes     | No         |
| Dictionary | Yes*    | Yes     | Keys: No   |

> `dict` preserves insertion order in Python 3.7+.

---

## Author Atul
