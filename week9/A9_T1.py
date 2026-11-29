
def main() -> None:
    print("Program starting.")
    print()
    Sum = 0.0

    while True:
        Feed = input("Insert a floating-point value (0 to stop): ")
        try:
            Value = float(Feed)
            if Value == 0:
                break
            Sum += Value
        except ValueError:
            print("Error! '{}' couldn't be converted to float.".format(Feed))

    print()
    print("Final sum is {:.2f}".format(Sum))
    print("Program ending.")
    return None

main()
