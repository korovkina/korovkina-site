# ===== 1
nums = [5, 10, 15, 20, 25, 30, 35, 40]
print(nums[3])
print(nums[-4])
# ===== 2
nums = [4, 8, 15, 16, 23, 42]
print(len(nums))
print(nums[0] + nums[-1])
# ===== 3
numbers = list(range(1, 20))
print(numbers[1::3])
# ===== 4
pets = ["cat", "dog", "parrot", "hamster"]
new_pets = ["dog", "rabbit"]
for pet in new_pets:
    if pet in pets:
        print("Такой питомец уже есть.")
    else:
        pets.append(pet)
        print(pets)
# ===== 5
planets = ["Mercury", "Venus", "Earth", "Mars"]
planets.append("Jupiter")
planets.remove("Venus")
planets.insert(planets.index("Mars"), "Moon")
print(planets)
# ===== 6
names = ["Olga", "Anna", "Sergey", "Ivan", "Dmitry"]
names.sort()
print(names)
print(sorted(names))
backwards = names.copy()
backwards.reverse()
print(backwards)
print(list(reversed(names)))
print(names[::-1])
# ===== 7
nums = [4, 2, 4, 5, 2, 4, 3]
print(nums.count(4))
first = nums.index(2)
print(nums.index(2, first + 1))
# ===== 8
cities = ["Moscow", "Paris", "London"]
more_cities = ["Dubai", "Oslo"]
cities.extend(more_cities)
print(", ".join(cities))
# ===== 9
prices = [100, 250, 400, 150, 300]
removed = prices.pop(-2)
print(removed)
print(prices)
# ===== 10
nums = [x for x in range(1, 21)]
print(nums)
# ===== 11
nums = [12, 7, 19, 3, 5, 10]
print(min(nums))
print(max(nums))
print(round(sum(nums) / len(nums), 2))
# ===== 12
nums = [1, 2, 3, 4, 5]
nums[len(nums) // 2] = 0
print(nums)
# ===== 13
s = "  apple , banana ,  kiwi "
fruits = [part.strip() for part in s.split(",")]
print(fruits)
# ===== 14
words = ["Python", "is", "fun"]
print(" ".join(words))
# ===== 15
names = ["Anna", "Bob", "Alexander", "Alice", "Eva"]
count = 0
for name in names:
    if len(name) > 4:
        count += 1
print(count)
# ===== 16
nums = [1, 2, 3, 2, 4, 3, 5, 1]
unique = []
for n in nums:
    if n not in unique:
        unique.append(n)
print(unique)
# ===== 17
number = 90417
digits = [int(ch) for ch in str(number)]
print(digits)
# ===== 18
words = ["apple", "pear", "peach", "banana", "plum"]
result = []
for word in words:
    if word.startswith("p"):
        result.append(word)
print(result)
# ===== 19
a = [4, 5, 6]
b = [1, 2, 3]
print(sorted(a + b, reverse=True))
# ===== 20
squares = [x * x for x in range(1, 21) if x * x > 50]
print(squares)
# ===== 21
words = ["pear", "apple", "pineapple", "kiwi"]
print(sorted(words, key=len, reverse=True))
# ===== 22
nums = [2, 3, 2, 5, 4, 2, 5, 3]
print(max(nums, key=nums.count))
# ===== 23
words = ["Python", "java", "C++", "rust", "JavaScript"]
result = []
for word in words:
    if word[0].isupper():
        result.append(word)
print(result)
# ===== 24
nums = [10, 5, 8, 20, 15]
rest = nums.copy()
rest.remove(max(rest))
print(max(rest))
# ===== 25
words = ["melon", "apple", "grape", "banana", "cherry"]
print(sorted(words, key=lambda w: w[-1]))
