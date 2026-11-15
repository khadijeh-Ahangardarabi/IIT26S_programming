
def readfile(sourcefile: str) -> str:
    filehandler = open(sourcefile, "r", encoding="UTF-8")
    content = ""
    Row = filehandler.readline()
    while Row != "":
        name = Row.strip()
        if name != "":
            content += name + ";"
        Row = filehandler.readline()
    filehandler.close()
    return content


def analyseNames(names: str) -> str:
    name_list = names.strip(";").split(";")
    name_count = len(name_list)
    shortest = name_list[0]
    longest = name_list[0]
    total_length = 0
    for name in name_list:
        if len(name) < len(shortest):
            shortest = name

        if len(name) > len(longest):
            longest = name
        total_length += len(name)
    average = total_length / name_count
    result = "{};{};{};{:.2f}".format(
        name_count,
        len(shortest),
        len(longest),
        average
    )

    return result

def main():
    print("Program starting.")
    print("This program analyses a list of names from a file.")
    filename = input("Insert filename to read: ")
    print('Reading names from "{}".'.format(filename))
    names = readfile(filename)
    print("Analysing names...")
    if names != "":
        result = analyseNames(names)
        results = result.split(";")
        print("Analysis complete!")
        print("#### REPORT BEGIN ####")
        print("Name count - {}".format(results[0]))
        print("Shortest name - {} chars".format(results[1]))
        print("Longest name - {} chars".format(results[2]))
        print("Average name - {} chars".format(results[3]))
        print("#### REPORT END ####")
    else:
        print("No names found in the file.")
    print("Program ending.")


main()
