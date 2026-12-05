# ===== 1
nums = [1, 2, 3, 4]

squares = {n: n ** 2 for n in nums}
print(squares)
# ===== 2
words = ["cat", "banana", "hi"]

lengths = {w: len(w) for w in words}
print(lengths)
# ===== 3
d = {"a": 1, "b": 4, "c": 7, "d": 8}

even = {k: v for k, v in d.items() if v % 2 == 0}
print(even)
# ===== 4
cities = {"russia": "Moscow", "france": "Paris"}

upper_keys = {k.upper(): v for k, v in cities.items()}
print(upper_keys)
# ===== 5
data = {"a": 1, "b": "hello", "c": "python", "d": 3}

only_str = {k: v for k, v in data.items() if isinstance(v, str)}
print(only_str)
# ===== 6
d = {"cat": 3, "dog": 5, "bird": 2}

swapped = {v: k for k, v in d.items()}
print(swapped)
# ===== 7
words = ["apple", "cat", "dog", "banana"]

first_letters = {w: w[0] for w in words}
print(first_letters)
# ===== 8
nums = [3, 15, 8, 20, 11]

squares = {n: n ** 2 for n in nums if n > 10}
print(squares)
# ===== 9
users = {
    "anna": {"age": 14, "city": "Moscow"},
    "ivan": {"age": 15, "city": "SPB"},
    "olga": {"age": 14, "city": "Kazan"}
}

cities = {name: info["city"] for name, info in users.items()}
print(cities)
# ===== 10
sales = [
    {"manager": "Anna", "items": {"pen": 4, "notebook": 2, "pencil": 10}},
    {"manager": "Olga", "items": {"pen": 1, "folder": 5}},
    {"manager": "Ivan", "items": {"notebook": 7, "pencil": 3, "pen": 2}},
    {"manager": "Egor", "items": {"pencil": 6, "folder": 2}},
]

popular = {item for sale in sales for item, count in sale["items"].items() if count >= 5}

totals = {
    sale["manager"]: sum(count for item, count in sale["items"].items() if item in popular)
    for sale in sales
}
print(totals)
