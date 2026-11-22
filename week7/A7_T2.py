
def analyseValues(values: list[int]) -> None:
    if len(values) == 0:
        print("There are no valid integers to analyse.")
    else:
        total = 0

        for number in values:
            total += number

        if total % 2 == 0:
            result = "even"
        else:
            result = "odd"

        print("There are {} integers in the list.".format(len(values)))
        print("Sum of the integers is {} and it's {}".format(total, result))


def main() -> None:
    print("Program starting.")

    values: list[int] = []

    user_input = input("Insert comma separated integers: ")

    items = user_input.split(",")

    for item in items:
        item = item.strip()

        try:
            number = int(item)
            values.append(number)

        except ValueError:
            print('Error: "{}" is not a valid integer.'.format(item))

    analyseValues(values)

    values.clear()

    print("Program ending.")


main()
