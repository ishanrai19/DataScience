"""
# nums = [1,2,3]

# nums.append(4)        # push_back
# print(nums)
# nums.extend([5,6])    # append multiple
# print(nums)
# nums.insert(1,100)    # insert at index
# print(nums)

# nums.remove(2)        # remove first occurrence
# print(nums)
# x = nums.pop()        # remove last
# print(nums)
# y = nums.pop(0)       # remove index
# print(nums)

# nums.sort()
# print(nums)
# nums.sort(reverse=True)
# print(nums)

# nums.reverse()
# print(nums)

# print(nums.count(3)
# )
# print(nums.index(100)
# )


# print(len(nums))

# print(sum(nums))

# print(max(nums))

# print(min(nums))

a,b = (10,20)
print(a)
print(b)

a,b = b,a

print(a)
print(b)

pairs = [(1,2),(3,4),(5,6)]

for x,y in pairs:
    print(x,y)

d = {"a":1,"b":2}

for key,value in d.items():
    print(key,value)

"""

"""

mpp = {"name":"Ishan", "age":23}

mpp["cgpa"] = 9.35

for k,v in mpp.items():
    print(k,v)
for k,v in mpp.items():
    print(k,v)

del mpp["age"]

print(mpp.keys())
print(mpp.values())
mpp.items()

mpp["cgpa"]=9.4

for k,v in mpp.items():
    print(k,v)
"""
"""

s = {1, 2, 3, 4, 5}
r = {4, 5, 6, 7, 8}
s.add(10)

s.remove(2)

s.discard(100)  # no error

print(30 in s)
print(f"Union: {s|r}")
print(f"Intersection: {s&r}")
print(f"Difference: {s-r}")
print(f"Symmetric Difference: {s^r}")

"""
nums = [1, 2, 3, 4, 5]
"""

# List Comprehension

nums2 = []

print(nums)

for x in nums:
    nums2.append(x * x)

print(nums2)

nums3 = [x * x for x in nums]

print(nums3)

l = [(a, b) for a in range(3) for b in range(2)]
print(l)

"""


# Dictionary Comprehension

sq = {x: x * x for x in nums}
print(sq)

even_sq_odd_cube = {x: (x * x if x % 2 == 0 else x**3) for x in nums}

print(even_sq_odd_cube)

# set comprehension

words = ["apple", "bat", "cat"]
lengths = {len(word) for word in words}

print(lengths)

x   