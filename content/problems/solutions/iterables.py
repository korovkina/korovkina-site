# ===== 1
nums = [3, 7, 2, 9, 4]

for n in nums:
    print(n, n ** 2)
# ===== 2
s = "Python"

vowels = "aeiou"
count = 0
for ch in s:
    print(ch)
    if ch.lower() in vowels:
        count += 1
print(count)
# ===== 3
grades = {"Anna": 5, "Ivan": 4, "Olga": 5}

for name, grade in grades.items():
    print(f"{name} got {grade}")
# ===== 4
for i in range(10, 21):
    print(i, end=" ")
print()

for i in range(10, 21):
    if i % 3 == 0:
        print(i, end=" ")
print()
# ===== 5
fruits = ["apple", "banana", "cherry"]

for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")
# ===== 6
colors = {"red", "blue", "green"}

for color in sorted(colors):
    print(color.upper())
# ===== 7
temps = (18, 22, 19, 25, 21)

biggest = temps[0]
for t in temps:
    if t > biggest:
        biggest = t
print(biggest)

for t in temps:
    if t > 20:
        print(t)
# ===== 8
points = [(2, 3), (5, 7), (1, 4)]

for x, y in points:
    print(x + y)
