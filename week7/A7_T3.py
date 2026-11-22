
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday",
            "Friday", "Saturnday", "Sunday")


def readFile(PFilename: str, PRows: list[str]) -> None:
    print('Reading file "{}".'.format(PFilename))

    PRows.clear()

    filehandler = open(PFilename, "r", encoding="UTF-8")

    # Skip header row
    Line = filehandler.readline()

    Line = filehandler.readline()

    while Line != "":
        Row = Line.rstrip()

        if Row != "":
            PRows.append(Row)

        Line = filehandler.readline()

    filehandler.close()


def analyseTimestamps(PRows: list[str], PResults: list[str]) -> None:
    print("Analysing timestamps.")

    PResults.clear()

    WeekdayTimestampAmount: list[int] = [0, 0, 0, 0, 0, 0, 0]

    for Row in PRows:
        for i in range(len(WEEKDAYS)):
            if Row.startswith(WEEKDAYS[i]):
                WeekdayTimestampAmount[i] += 1

    for i in range(len(WEEKDAYS)):
        result = "{};{}".format(
            WEEKDAYS[i],
            WeekdayTimestampAmount[i]
        )

        PResults.append(result)

    WeekdayTimestampAmount.clear()


def displayResults(PResults: list[str]) -> None:
    print("Displaying results.")
    print("### Timestamp analysis ###")

    for result in PResults:
        values = result.split(";")

        print(" - {} {} stamps".format(values[0], values[1]))

    print("### Timestamp analysis ###")


def main() -> None:
    print("Program starting.")

    Rows: list[str] = []
    Results: list[str] = []

    filename = input("Insert filename: ")

    readFile(filename, Rows)

    analyseTimestamps(Rows, Results)

    displayResults(Results)

    Rows.clear()
    Results.clear()

    print("Program ending.")


main()
