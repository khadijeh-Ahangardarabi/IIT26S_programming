
import sys

def main() -> None:
    print("Program starting.")
    Filename = input("Insert filename: ")

    try:
        File = open(Filename, "r", encoding="utf-8")
        Content = File.read()
        File.close()

        print("## {} ##".format(Filename))
        print(Content.rstrip("\n"))
        print("## {} ##".format(Filename))

    except FileNotFoundError:
        print('Error! File "{}" not found.'.format(Filename))
        sys.exit(1)

    print("Program ending.")
    return None

main()
