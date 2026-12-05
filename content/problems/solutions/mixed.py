# ===== 1
names = ["  alice", "BOB ", "  charlie  "]

result = [name.strip().capitalize() for name in names]
print(result)
# ===== 2
sentence = "Python is a great language"

lengths = {word: len(word) for word in sentence.split()}
print(lengths)
# ===== 3
nums = [3, 8, 1, 6, 5, 4]

squares = [n * n for n in nums if n % 2 == 0]
print(sorted(squares, reverse=True))
# ===== 4
full_names = ["Ivan Petrov", "Anna Smirnova", "Oleg Ivanov"]

initials = []
for full_name in full_names:
    first, last = full_name.split()
    initials.append(first[0] + "." + last[0] + ".")
print(initials)
# ===== 5
stock = {"apple": 5, "banana": 0, "cherry": 12, "plum": 0}

out_of_stock = [name for name, count in stock.items() if count == 0]
in_stock = {name: count for name, count in stock.items() if count > 0}
print(out_of_stock)
print(in_stock)
# ===== 6
prices = {"book": 400, "pen": 50, "bag": 1200}

discounted = {name: round(price * 0.9) for name, price in prices.items()}
print(discounted)
print(max(discounted, key=discounted.get))
# ===== 7
words = ["level", "Python", "Anna", "radar", "code"]

palindromes = [w for w in words if w.lower() == w.lower()[::-1]]
print(palindromes)
# ===== 8
a = [1, 2, 3, 4]
b = [3, 4, 5, 6, 1]

print(list(dict.fromkeys(a + b)))
# ===== 9
config = "host=localhost;port=8080;debug=true"

settings = {}
for pair in config.split(";"):
    key, value = pair.split("=")
    settings[key] = value
print(settings)
# ===== 10
emails = ["anna@gmail.com", "oleg@yandex.ru", "ivan@gmail.com", "kate@mail.ru"]

by_domain = {}
for email in emails:
    login, domain = email.split("@")
    if domain not in by_domain:
        by_domain[domain] = []
    by_domain[domain].append(login)
print(by_domain)
# ===== 11
grades = {"Anna": [5, 4, 5], "Oleg": [3, 4, 3], "Kate": [5, 5, 5]}

averages = {name: round(sum(marks) / len(marks), 2) for name, marks in grades.items()}
print(averages)
best = sorted(name for name, avg in averages.items() if avg >= 4.5)
print(best)
# ===== 12
text = "the cat and the dog and the bird"

counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
top = max(counts, key=counts.get)
print(top, counts[top])
# ===== 13
title = "  Как решать задачи на окна?!  "

clean = "".join(ch for ch in title.lower() if ch.isalnum() or ch == " ")
print("-".join(clean.split()))
# ===== 14
matrix = [[1, 2, 3],
          [4, 5, 6]]

transposed = [[row[j] for row in matrix] for j in range(len(matrix[0]))]
print(transposed)
# ===== 15
cart = [
    {"name": "milk", "price": 90, "qty": 2},
    {"name": "bread", "price": 60, "qty": 1},
    {"name": "eggs", "price": 120, "qty": 3},
]

total = sum(item["price"] * item["qty"] for item in cart)
print(total)
many = [item["name"].upper() for item in cart if item["qty"] > 1]
print(", ".join(many))
