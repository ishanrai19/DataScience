'''
"""
arr = [3, 2, 4, 5, -1, 62, 1, 100, 69]

n = len(arr)

# for x in range(n):
#     for y in range(0, n - x - 1):
#         if arr[y] > arr[y + 1]:
#             arr[y], arr[y + 1] = arr[y + 1], arr[y]

arr.sort()
print(arr)


# mini = float("inf")
# maxi = float("-inf")
# for x in range(n):
#     if arr[x] > maxi:
#         maxi = arr[x]
#     if arr[x] < mini:
#         mini = arr[x]

maxi = max(arr)
mini = min(arr)

print(f"Maximum = {maxi}, Minimum = {mini}")

# l = 0
# r = n - 1
# while l < r:
#     arr[l], arr[r] = arr[r], arr[l]
#     l += 1
#     r -= 1
arr = arr[::-1]
print(arr)

"""

"""
comprehension practice
"""
nums = [1, 2, 3, 4, 5, 6, 7, 8]

squares = [x * x for x in nums]

# for x in nums:
#     squares.append(x * x)

print(squares)

evens = [x for x in nums if x % 2 == 0]
# for x in nums:
#     if x % 2 == 0:
#         evens.append(x)

print(evens)

words = ["apple", "banana", "cat"]

upper = [w.upper() for w in words]

# for word in words:
#     upper.append(word.upper())

print(upper)

lengths = [len(w) for w in words]

# for word in words:
#     lengths.append(len(word))

print(lengths)

matrix = [[1, 2], [3, 4], [5, 6]]

flat = [x for row in matrix for x in row]

# for row in matrix:
#     for x in row:
#         flat.append(x)

print(flat)

word = "qwertyuioplkjhgfddsazxcvbnmcoehcbwnoxmwnyoaxjjpqomz ouTQtqqPQOQPOqppppijo"

counter = {}

for ch in word:
    if ch in counter:
        counter[ch] += 1
    else:
        counter[ch] = 1

print(counter.items())

'''

patients = [
    {"id": "P001", "age": 45, "mutation": "TP53"},
    {"id": "P002", "age": 62, "mutation": "BRCA1"},
    {"id": "P003", "age": 38, "mutation": "PIK3CA"},
    {"id": "P004", "age": 55, "mutation": "TP53"},
    {"id": "P005", "age": 49, "mutation": "BRCA2"},
    {"id": "P006", "age": 67, "mutation": "EGFR"},
    {"id": "P007", "age": 41, "mutation": "PIK3CA"},
    {"id": "P008", "age": 53, "mutation": "KRAS"},
    {"id": "P009", "age": 36, "mutation": "BRCA1"},
    {"id": "P010", "age": 59, "mutation": "TP53"},
]

# write comprehensions to filter age>50, count mutations, get sorted unique mutations

patients_over50 = [p for p in patients if p["age"] > 50]



print(patients_over50)

sorted_mutation =sorted({p["mutation"] for p in patients})
print(sorted_mutation)

mutation_count = {m:sum(p["mutation"]==m for p in patients) for m in sorted_mutation}
print(mutation_count)
