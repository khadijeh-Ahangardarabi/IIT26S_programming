import datetime

MONTHS = (
    "January", "February", "March",
    "April", "May", "June",
    "July", "August", "September",
    "October", "November", "December"
)

WEEKDAYS = (
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
)

def readTimestamps(PFilename, PTimestamps):
    File = open(PFilename, "r")

    # Assumed format because the datasets were not provided.
    for Line in File:
        if Line.strip() != "":
            Timestamp = datetime.datetime.strptime(
                Line.strip(), "%d.%m.%Y %H:%M"
            )
            PTimestamps.append(Timestamp)

    File.close()

def calculateYears(PYear, PTimestamps):
    Amount = 0

    for Timestamp in PTimestamps:
        if Timestamp.year == PYear:
            Amount += 1

    return Amount

def calculateMonths(PMonth, PTimestamps):
    Amount = 0

    for Timestamp in PTimestamps:
        if MONTHS[Timestamp.month - 1] == PMonth:
            Amount += 1

    return Amount

def calculateWeekdays(PWeekday, PTimestamps):
    Amount = 0

    for Timestamp in PTimestamps:
        if WEEKDAYS[Timestamp.weekday()] == PWeekday:
            Amount += 1

    return Amount