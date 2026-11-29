
import sys

def main() -> None:
    print("Program starting.")
    Code = int(input("Insert exit code(0-255): "))

    if Code == 0:
        print("Clean exit")
    else:
        print("Error exit")

    sys.exit(Code)

main()
