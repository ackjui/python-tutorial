ages = {"Mohit": 34, "Rohit": 31}
ages["Ruchi"] = 29 #put
print(ages["Rohit"]) #get -> keyError if missing
print(ages.get("Amit")) #None, no error
print(ages.get("Amit", 0)) # 0 -> getOrDefault
print("Rohit" in ages)

for name, age in ages.items():
    print(name, age)

removed = ages.pop("Ruchi")

print({"x":1}|{"y":2})
print(ages)


counts = {}
for word in "a b a c a b".split():
    counts[word] = counts.get(word, 0) + 1

print(counts)

#Sets

a = {1, 2, 3}
b = {2, 3, 4}

print(a & b, a | b, a - b)
empty = set()
