nums = [1, 2, 3, 4, 5]

nums.append(10)
nums.insert(1, -4)
print(nums)
nums.pop()
print(nums)

print(nums[0], nums[-1])
print(nums[0:3])
print(nums[:3], nums[::-1])

print(sum(nums), min(nums), max(nums))

print(8 in nums)
print(-4 in nums)

print(sorted(nums))

nums.sort(reverse=True)

print(nums)

words = ["banana", "Apple", "cherry"]
print(sorted(words, key=str.lower))
print(sorted(words, key=len))

words = words.sort()

print(words)

point = (3,4)
x, y = point
print(x, y)

a, b = 1, 2
a, b = b, a
first, *rest = [1,2,3,4,5]

print(first)
print(rest)


