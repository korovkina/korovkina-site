# ===== 1
nums = [10, 20, 30, 40]

for i in range(len(nums) - 1):
    print(nums[i], nums[i + 1])
# ===== 2
nums = [10, 20, 30, 40]

for i in range(1, len(nums)):
    print(nums[i], nums[i - 1])
# ===== 3
nums = [1, 2, 3, 4, 5]

for i in range(len(nums) - 2):
    print(nums[i], nums[i + 2])
# ===== 4
nums = [1, 2, 2, 3, 4, 4, 5]

result = []
for i in range(len(nums) - 1):
    if nums[i] == nums[i + 1]:
        result.append(nums[i])
print(result)
# ===== 5
a = [9, 7, 7, 4, 1]
b = [5, 3, 4, 2, 1]

found = False
for i in range(len(a) - 1):
    if a[i] < a[i + 1]:
        found = True
        break
print(found)

found = False
for i in range(len(b) - 1):
    if b[i] < b[i + 1]:
        found = True
        break
print(found)
# ===== 6
nums = [10, 15, 18, 30]

diffs = []
for i in range(len(nums) - 1):
    diffs.append(nums[i + 1] - nums[i])
print(diffs)
# ===== 7
a = [1, 2, 3, 4, 5]
b = [1, 2, 2, 3, 4]

is_growing = True
for i in range(len(a) - 1):
    if a[i] >= a[i + 1]:
        is_growing = False
        break
print(is_growing)

is_growing = True
for i in range(len(b) - 1):
    if b[i] >= b[i + 1]:
        is_growing = False
        break
print(is_growing)
# ===== 8
nums = [1, 2, 3, 4, 5]

left = 0
right = len(nums) - 1
while left < right:
    print(nums[left], nums[right])
    left += 1
    right -= 1
# ===== 9
words = ["level", "python", "abba"]

for word in words:
    left = 0
    right = len(word) - 1
    is_palindrome = True
    while left < right:
        if word[left] != word[right]:
            is_palindrome = False
            break
        left += 1
        right -= 1
    print(word, is_palindrome)
# ===== 10
nums = [1, 2, 3, 4, 6, 8]
target = 10

left = 0
right = len(nums) - 1
found = False
while left < right:
    total = nums[left] + nums[right]
    if total == target:
        print(nums[left], nums[right])
        found = True
        break
    elif total < target:
        left += 1
    else:
        right -= 1
if not found:
    print(None)
