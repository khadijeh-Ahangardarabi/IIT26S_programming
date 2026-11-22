
def collectIntegers(numbers: list[int]) -> None:
    print("Collect positive integers.")

    while True:
        number = int(input("Insert positive integer(negative stops): "))

        if number < 0:
            break

        if number > 0:
            numbers.append(number)

    print("Stopped collecting positive integers.")


def displayIntegers(numbers: list[int]) -> None:
    if len(numbers) == 0:
        print("There are no integers to display.")
    else:
        print("Displaying {} integers:".format(len(numbers)))

        for i in range(len(numbers)):
            print("- Index {} => Ordinal {} => Integer {}".format(
                i, i + 1, numbers[i]
            ))


def main() -> None:
    print("Program starting.")

    numbers: list[int] = []

    collectIntegers(numbers)
    displayIntegers(numbers)

    numbers.clear()

    print("Program ending.")


main()
