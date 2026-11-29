

def collectColor(PColor: str) -> int:
    Value = int(input("Insert {}: ".format(PColor)))

    if Value < 0 or Value > 255:
        raise ValueError("Value out of range.")

    return Value

def main() -> None:
    print("Program starting.")

    try:
        Red = collectColor("red")
        Green = collectColor("green")
        Blue = collectColor("blue")

        Hex = "#{:02x}{:02x}{:02x}".format(Red, Green, Blue)

        print("RGB Details:")
        print("- Red {}".format(Red))
        print("- Green {}".format(Green))
        print("- Blue {}".format(Blue))
        print("- Hex {}".format(Hex))

    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")

    print("Program ending.")
    return None

main()
