# ===== 1
person = {"name": "Alice", "age": 25, "city": "Paris"}
print(person["name"])
print(person["city"])
# ===== 2
person = {"name": "Bob", "age": 30}
person["age"] = 31
person["city"] = "London"
print(person)
# ===== 3
student = {"name": "Kate", "grade": "A"}
student["age"] = 18
del student["grade"]
print(student)
# ===== 4
info = {"login": "user123", "password": "qwerty"}
keys = ["login", "email"]
for key in keys:
    if key in info:
        print(info[key])
    else:
        print("Нет такого ключа.")
# ===== 5
scores = {"Alice": 90, "Bob": 75, "Charlie": 82}
for name, score in scores.items():
    print(f"{name} → {score}")
# ===== 6
nums = {"a": 3, "b": 7, "c": 2}
print(sum(nums.values()))
# ===== 7
colors = {"red": "#FF0000", "green": "#00FF00", "blue": "#0000FF"}
reversed_colors = {}
for name, code in colors.items():
    reversed_colors[code] = name
print(reversed_colors)
# ===== 8
word = "banana"
freq = {}
for letter in word:
    freq[letter] = freq.get(letter, 0) + 1
print(freq)
# ===== 9
students = {
    "Alice": {"age": 20, "grade": "A"},
    "Bob": {"age": 22, "grade": "B"}
}
bob = students["Bob"]
print(bob["age"], bob["grade"])
# ===== 10
product = {"name": "Laptop", "price": 1200, "brand": "Dell"}
print(f"Товар: {product['name']} ({product['brand']})")
print(f"Цена: {product['price']}$")
