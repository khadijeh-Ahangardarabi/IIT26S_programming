
def showMenu() -> None:
    print("Options:")
    print("1 - Insert line")
    print("2 - Save lines")
    print("0 - Exit")
    return None

def saveLines(PLines: list) -> None:
    Filename = input("Insert filename: ")

    File = open(Filename, "w", encoding="utf-8")

    for Line in PLines:
        File.write(Line + "\n")

    File.close()
    return None

def main() -> None:
    print("Program starting.")
    Lines = []

    try:
        while True:
            showMenu()
            Choice = input("Your choice: ")

            if Choice == "1":
                Line = input("Insert text: ")
                Lines.append(Line)

            elif Choice == "2":
                saveLines(Lines)

            elif Choice == "0":
                break

            else:
                print("Unknown option.")

            print()

    except KeyboardInterrupt:
        if len(Lines) == 0:
            print("Keyboard interrupt! Program closing suddenly.")
        else:
            print("Keyboard interrupt and unsaved progress!")
            Answer = input("Save before quit(y/n)?: ")

            if Answer.lower() == "y":
                saveLines(Lines)

    print("Program ending.")
    return None

main()
