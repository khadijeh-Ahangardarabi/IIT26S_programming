def showOptions():
    print("Options:")
    print("1 - Read values")
    print("2 - Amount of values")
    print("3 - Calculate sum of values")
    print("4 - Calculate average of values")
    print("0 - Exit")

def readValues(PFilename):
    Values = []
    File = open(PFilename, "r")

    for Line in File:
        if Line.strip() != "":
            Values.append(float(Line.strip()))

    File.close()
    return Values

def calculateSum(PValues):
    return round(sum(PValues), 1)

def calculateAverage(PValues):
    if len(PValues) == 0:
        return 0.0

    return round(sum(PValues) / len(PValues), 1)

def main():
    print("Program starting.")
    Values = []

    while True:
        showOptions()
        Choice = int(input("Your choice: "))

        if Choice == 1:
            Filename = input("Insert filename: ")
            Values = readValues(Filename)

        elif Choice == 2:
            print("Amount of values", len(Values))

        elif Choice == 3:
            print("Sum of values", calculateSum(Values))

        elif Choice == 4:
            print("Average of values", calculateAverage(Values))

        elif Choice == 0:
            print("Exiting program.")
            break

        print()

    print("\nProgram ending.")

main()