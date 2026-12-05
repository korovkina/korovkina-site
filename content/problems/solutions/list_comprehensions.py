# ===== 1
nums = [-3, 5, 0, 12, -7, 9, -1]

positive = [n for n in nums if n > 0]
print(positive)
# ===== 2
nums = list(range(1, 21))

squares = [n ** 2 for n in nums if n % 2 == 0]
print(squares)
# ===== 3
words = ["hi", "cat3", "dog", "7up", "apple2"]

no_digits = [w for w in words if w.isalpha()]
print(no_digits)
# ===== 4
lines = ["hello", "", "world", " ", "python", ""]

non_empty = [line for line in lines if line.strip() != ""]
print(non_empty)
# ===== 5
result = [n for n in range(1, 101)
          if (n % 3 == 0 or n % 5 == 0) and n % 15 != 0]
print(result)
# ===== 6
a = [1, 2, 3, 4, 5]
b = [10, 20, 30, 40, 50]

pairs = [(x, y) for x, y in zip(a, b) if x % 2 == 1 and y > 20]
print(pairs)
# ===== 7
words = ["cat", "elephant", "dog", "hippopotamus", "ant", "tiger"]

average = sum(len(w) for w in words) / len(words)
long_words = [w for w in words if len(w) > average]
print(long_words)
# ===== 8
raw = ["10", "abc", "25", "-3", "4.5", "0"]

ints = [int(s) for s in raw if s.lstrip("-").isdigit()]
print(ints)
# ===== 9
nums = [1, 2, 3, 4, 5]

pairs = [(a, b) for a in nums for b in nums if (a + b) % 2 == 0]
print(pairs)
# ===== 10
text = "happy little bunny is hopping across a green valley"

doubled = [w for w in text.split() if any(c1 == c2 for c1, c2 in zip(w, w[1:]))]
print(doubled)
