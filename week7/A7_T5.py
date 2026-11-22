
DELIMITER = ";"

WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday",
            "Friday", "Saturnday", "Sunday")


class TIMESTAMP:
    weekday = ""
    hour = ""
    consumption = 0.0
    price = 0.0


class DAY_USAGE:
    weekday = ""
    consumption = 0.0
    cost = 0.0


def readFile(PFilename: str, PTimestamps: list[TIMESTAMP]) -> None:
    print('Reading file "{}".'.format(PFilename))

    PTimestamps.clear()

    filehandler = open(PFilename, "r", encoding="UTF-8")

    # Skip header
    Line = filehandler.readline()

    Line = filehandler.readline()

    while Line != "":
        Row = Line.rstrip()

        if Row != "":
            Columns = Row.split(DELIMITER)

            Timestamp = TIMESTAMP()

            Timestamp.weekday = Columns[0]
            Timestamp.hour = Columns[1]
            Timestamp.consumption = float(Columns[2])
            Timestamp.price = float(Columns[3])

            PTimestamps.append(Timestamp)

            Columns.clear()

        Line = filehandler.readline()

    filehandler.close()


def analyseTimestamps(
    PTimestamps: list[TIMESTAMP],
    PResults: list[DAY_USAGE]
) -> None:
    print("Analysing timestamps.")

    PResults.clear()

    for weekday in WEEKDAYS:
        Day = DAY_USAGE()

        Day.weekday = weekday
        Day.consumption = 0.0
        Day.cost = 0.0

        for Timestamp in PTimestamps:
            if Timestamp.weekday == weekday:
                Day.consumption += Timestamp.consumption
                Day.cost += Timestamp.consumption * Timestamp.price

        PResults.append(Day)


def displayResults(PResults: list[DAY_USAGE]) -> None:
    print("Displaying results.")
    print("### Electricity consumption summary ###")

    for Day in PResults:
        print(" - {} usage {:.2f} kWh, cost {:.2f} €".format(
            Day.weekday,
            Day.consumption,
            Day.cost
        ))

    print("### Electricity consumption summary ###")


def main() -> None:
    print("Program starting.")

    Timestamps: list[TIMESTAMP] = []
    Results: list[DAY_USAGE] = []

    filename = input("Insert filename: ")

    readFile(filename, Timestamps)

    analyseTimestamps(Timestamps, Results)

    displayResults(Results)

    Timestamps.clear()
    Results.clear()

    print("Program ending.")


main()
