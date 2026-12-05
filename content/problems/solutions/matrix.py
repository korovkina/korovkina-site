# ===== 1
matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]

total = 0
for row in matrix:
    for x in row:
        total += x
print(total)
# ===== 2
matrix = [[5, 12, 7],
          [3, 9, 15],
          [10, 1, 8]]
k = 7

count = 0
for row in matrix:
    for x in row:
        if x > k:
            count += 1
print(count)
# ===== 3
matrix = [[4, -2, 7],
          [0, 5, -6],
          [3, 8, 1]]

smallest = matrix[0][0]
for row in matrix:
    for x in row:
        if x < smallest:
            smallest = x
print(smallest)
# ===== 4
matrix = [[2, 4, 6],
          [1, 1, 1],
          [5, 0, 5]]

sums = []
for row in matrix:
    sums.append(sum(row))
print(sums)
# ===== 5
matrix = [[3, 1, 4],
          [9, 0, 0],
          [2, 6, 1],
          [1, 5, 3]]

best_index = 0
best_sum = sum(matrix[0])
for i in range(len(matrix)):
    row_sum = sum(matrix[i])
    if row_sum > best_sum:
        best_sum = row_sum
        best_index = i
print(best_index)
# ===== 6
matrix = [[1, 2, 3],
          [4, 5, 6]]

sums = []
for j in range(len(matrix[0])):
    column_sum = 0
    for row in matrix:
        column_sum += row[j]
    sums.append(column_sum)
print(sums)
# ===== 7
matrix = [[3, 8, 1],
          [6, 2, 9]]
targets = [9, 7]

for target in targets:
    found = False
    for row in matrix:
        if target in row:
            found = True
    print(found)
# ===== 8
matrix = [[1, 0, 3],
          [4, 5, 6],
          [0, 0, 7],
          [8, 9, 0]]

count = 0
for row in matrix:
    if 0 in row:
        count += 1
print(count)
# ===== 9
matrix = [[1, 3, 5, 2],
          [2, 4, 7, 9],
          [6, 1, 8, 3],
          [2, 2, 1, 1]]

best_index = 0
best_count = 0
for i in range(len(matrix)):
    evens = 0
    for x in matrix[i]:
        if x % 2 == 0:
            evens += 1
    if evens > best_count:
        best_count = evens
        best_index = i
print(best_index)
# ===== 10
a = [[1, 2, 3],
     [0, 5, 9],
     [-3, -1, 4]]
b = [[1, 2, 3],
     [4, 4, 6],
     [7, 8, 9]]

for m in [a, b]:
    ok = True
    for row in m:
        for j in range(1, len(row)):
            if row[j] <= row[j - 1]:
                ok = False
    print(ok)
