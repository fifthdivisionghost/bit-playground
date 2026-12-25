import bits


def convert():
    base = int(input("From base (2-16): "))
    value = bits.from_base(input("Number: "), base)
    for name, target in (("Binary", 2), ("Octal", 8), ("Decimal", 10), ("Hex", 16)):
        print(f"{name:<8}: {bits.to_base(value, target)}")


def compare():
    a, b = int(input("a: ")), int(input("b: "))
    width = max(8, len(bits.to_base(max(a, b), 2)))
    print(*bits.truth_table(a, b, width), sep="\n")


def floats():
    total, equal, close = bits.float_demo()
    print(f"0.1 + 0.2          = {total}")
    print(f"equal to 0.3?        {equal}")
    print(f"within 0.000000001?  {close}")


MENU = {"1": ("Convert a number", convert),
        "2": ("AND, OR and XOR", compare),
        "3": ("Why 0.1 + 0.2 is not 0.3", floats)}


def main():
    while True:
        print()
        for key, (name, _) in MENU.items():
            print(f"{key}) {name}")
        choice = input("Pick one (q to quit): ").strip()
        if choice == "q":
            break
        if choice not in MENU:
            print("Unknown choice.")
            continue
        try:
            MENU[choice][1]()
        except ValueError as error:
            print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
