
def readValues(sourcefile: str) -> str:
    filehandler = open(sourcefile, "r", encoding="UTF-8")
    values = ""
    Row = filehandler.readline()
    while Row != "":
        values += Row.strip() + ";"
        Row = filehandler.readline()
    filehandler.close()
    values = values.strip(";")
    return values

def analyseNumbers(values: str) -> str:
    numbers = values.split(";")
    count = len(numbers)
    total = 0
    greatest = int(numbers[0])
    for number in numbers:
        number = int(number)
        total += number
        if number > greatest:
            greatest = number
    average = total / count
    result = "{};{};{};{:.2f}".format(
        count,
        total,
        greatest,
        average
    )

    return result
def displayResults(filename: str, result: str) -> None:
    results = result.split(";")
    print("#### Number analysis - START ####")
    print('File "{}" results:'.format(filename))
    print("Count;Sum;Greatest;Average")
    print("{};{};{};{}".format(
        results[0],
        results[1],
        results[2],
        results[3]
    ))
    print()
    print("#### Number analysis - END ####")
def main():
    print("Program starting.")
    filename = input("Insert filename: ")
    values = readValues(filename)
    result = analyseNumbers(values)
    displayResults(filename, result)
    print("Program ending.")
main()
