def readfile(sourcefile: str) -> str:
    filehandler = open(sourcefile, "r" , encoding="UTF-8")
    content = ""
    Row = filehandler.readline()
    while Row != "":
        content += Row
        Row = filehandler.readline()
    filehandler.close()
    return content
def analyze_names(content,str)-> str:
    names = content.split(";")
    name_count = len(names)
    shortest_name = len(names[0])
    longest_name = len(names[0])
    total_length = 0
    for name in names:
        if len(name) < shortest_name:
            shortest_name = len(name)

        if len(name) > longest_name:
            longest_name = len(name)

        total_length += len(name)

    average_length = total_length / name_count
    report = ""
    report += "Name count - " + str(name_count) + "\n"
    report += "Shortest name - " + str(shortest_name) + " chars\n"
    report += "Longest name - " + str(longest_name) + " chars\n"
    report += "Average name - {:.2f} chars".format(average_length)
    return report

def main():
    print("Program starting.")
    print("This program analyses a list of names from a file.")
    filename = input("Insert filename to read: ")
    print('Reading names from "{}".'.format(filename))
    content = readfile(filename)
    print("Analysing names...")
    report = analyze_names(content)
    print("Analysis complete!")
    print("#### REPORT BEGIN ####")
    print(report)
    print("#### REPORT END ####")
    print("Program ending.")


main()
