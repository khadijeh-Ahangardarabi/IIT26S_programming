import A8_T4_Lib

def showOptions():
    print("Options:")
    print("1 - Calculate amount of timestamps during year")
    print("2 - Calculate amount of timestamps during month")
    print("3 - Calculate amount of timestamps during weekday")
    print("0 - Exit")

def main():
    print("Program starting.")
    Timestamps = []

    Filename = input("Insert filename: ")
    A8_T4_Lib.readTimestamps(Filename, Timestamps)

    while True:
        showOptions()
        Choice = int(input("Your choice: "))

        if Choice == 1:
            Year = int(input("Insert year: "))
            Amount = A8_T4_Lib.calculateYears(Year, Timestamps)
            print(f"Amount of timestamps during year '{Year}' is {Amount}")

        elif Choice == 2:
            Month = input("Insert month: ")
            Amount = A8_T4_Lib.calculateMonths(Month, Timestamps)
            print(f"Amount of timestamps during month '{Month}' is {Amount}")

        elif Choice == 3:
            Weekday = input("Insert weekday: ")
            Amount = A8_T4_Lib.calculateWeekdays(Weekday, Timestamps)
            print(f"Amount of timestamps during weekday '{Weekday}' is {Amount}")

        elif Choice == 0:
            print("Exiting program.")
            break

        print()

    print("\nProgram ending.")

main()