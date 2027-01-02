def read_numbers() -> list[float]:
    """Ask for numbers until the user types 'done'; return them as floats."""
    numbers = []
    while True:
        text = input("Number or 'done' : ").strip()
        if text.lower() == "done":
            return numbers

        try:
            numbers.append(float(text))
        except ValueError:
            print(f"'{text}' is not a number, try again")

def summarise(numbers: list[float]) -> tuple[int, float, float] | None:
    count = len(numbers)
    total = sum(numbers)
    average = count/total
    return (count, total, average)

def main():
    print(summarise(read_numbers()))

if __name__ == '__main__':
    main()

