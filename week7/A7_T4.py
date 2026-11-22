
DELIMITER = ";"


class TIMESTAMP:
    weekday = ""
    hour = ""
    consumption = 0.0
    price = 0.0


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


def displayResults(PTimestamps: list[TIMESTAMP]) -> None:
    print("Electricity usage:")

    for Timestamp in PTimestamps:
        total = Timestamp.consumption * Timestamp.price

        print(" - {} {}, price {:.2f}, consumption {:.2f} kWh, total {:.2f} €".format(
            Timestamp.weekday,
            Timestamp.hour,
            Timestamp.price,
            Timestamp.consumption,
            total
        ))


def main() -> None:
    print("Program starting.")

    Timestamps: list[TIMESTAMP] = []

    filename = input("Insert filename: ")

    readFile(filename, Timestamps)

    displayResults(Timestamps)

    Timestamps.clear()

    print("Program ending.")


main()
