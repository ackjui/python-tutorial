for i in range(0, 10, 3):
    print(i)

fruits = ["apple", "mango"]

for i, fruit in enumerate(fruits, start=1):
    print(i, fruit)

for name, qty in zip(["a", "b"], [1, 2]):
    print(name, qty)

n = 5
while n > 0:
    n -= 2
    print(n)

for i in range(5):
    print(f"i in range : {i}")

for x in [3, 5, 7]:
    if x % 2 == 0:
        print(f"Found even : {x}")
        break
else:
    print("no even found")
