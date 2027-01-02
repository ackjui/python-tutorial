def format_name(first: str, last: str, middle: str="") -> str:
    if middle:
        return f"{first} {middle} {last}"
    else:
        return f"{first} {last}"

def format_name_v2(first: str, last: str, middle: str = "") -> str:
    name = [first, middle, last]
    return (" ").join(n.strip() for n in name if n.strip())

def main():
    print(format_name("Rohit", "Rawat"))
    print(format_name("Rohit", "Rawat", "Aswal"))
    print(format_name_v2("Rohit", "Rawat"))
    print(format_name_v2("Rohit", "Rawat", "Aswal"))

if __name__ == "__main__":
    main()
