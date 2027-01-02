
def greet(name, greeting="hello"):
    return f"{greeting} {name}!"


print(greet("Rohit"))
print(greet("Mohit", "Namaste"))
print(greet(greeting="Hi", name="Ravi"))


def share(total: float, people: int) -> float:
    return total/people

def add_item(item, items=[]):
    items.append(item)
    return items

def add_item_cr(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items


print(add_item(2))
print(add_item(3))

print(add_item_cr(4))
print(add_item_cr(5))
