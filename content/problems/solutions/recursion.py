# ===== 1
def print_numbers(n):
    if n == 0:
        return
    print_numbers(n - 1)
    print(n)


print_numbers(5)
# ===== 2
def reverse_numbers(n):
    if n == 0:
        return
    print(n)
    reverse_numbers(n - 1)


reverse_numbers(5)
# ===== 3
def sum_n(n):
    if n == 0:
        return 0
    return n + sum_n(n - 1)


print(sum_n(5))
print(sum_n(1))
print(sum_n(100))
# ===== 4
def digit_sum(n):
    if n == 0:
        return 0
    return n % 10 + digit_sum(n // 10)


print(digit_sum(483))
print(digit_sum(7))
# ===== 5
def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)


print(count_digits(5821))
print(count_digits(7))
print(count_digits(0))
# ===== 6
def reverse_string(s):
    if s == "":
        return ""
    return reverse_string(s[1:]) + s[0]


print(reverse_string("python"))
print(reverse_string("рыба"))
# ===== 7
def is_palindrome(s):
    if len(s) < 2:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])


print(is_palindrome("level"))
print(is_palindrome("python"))
print(is_palindrome("abba"))
# ===== 8
def find_max(arr):
    if len(arr) == 1:
        return arr[0]
    rest = find_max(arr[1:])
    if arr[0] > rest:
        return arr[0]
    return rest


print(find_max([3, 8, 2, 11, 5]))
print(find_max([-4, -9, -1]))
# ===== 9
def count_elements(arr):
    count = 0
    for x in arr:
        if isinstance(x, list):
            count += count_elements(x)
        else:
            count += 1
    return count


print(count_elements([1, [2, 3], [4, [5, 6]]]))
print(count_elements([]))
print(count_elements([[[]], 7]))
# ===== 10
files = {
    "documents": {
        "notes.txt": None,
        "school": {
            "math.txt": None
        }
    },
    "photo.jpg": None
}


def print_paths(tree, prefix=""):
    for name, value in tree.items():
        if value is None:
            print(prefix + name)
        else:
            print_paths(value, prefix + name + "/")


print_paths(files)
