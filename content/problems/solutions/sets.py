# ===== 1
nums = [1, 2, 2, 3, 4, 4, 5]
unique = set(nums)
print(unique)
print(len(nums), len(unique))
# ===== 2
s = "programming"
print(sorted(set(s)))
# ===== 3
colors = {"red", "blue", "green"}
colors.add("yellow")
print(sorted(colors))
# ===== 4
nums = {1, 2, 3, 4}
nums.discard(5)
nums.discard(3)
print(nums)
# ===== 5
letters = {"a", "b", "c", "d"}
removed = letters.pop()
print(removed not in letters)
print(len(letters))
# ===== 6
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a & b)
# ===== 7
x = {"cat", "dog"}
y = {"dog", "bird"}
print(sorted(x | y))
# ===== 8
base = {1, 2, 3}
extra = {3, 4, 5}
base.update(extra)
print(base)
# ===== 9
students_math = {"Anna", "Ivan", "Olga", "Lena"}
students_physics = {"Ivan", "Lena"}
print(sorted(students_math - students_physics))
# ===== 10
words = ["apple", "banana", "cherry", "apple", "banana"]
unique = set(words)
print(sorted(unique))
print("cherry" in unique)
