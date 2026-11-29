import time

def showOptions():
    print("Options:")
    print("1 - Set pause duration")
    print("2 - Activate pause")
    print("0 - Exit")

def main():
    print("Program starting.")
    Duration = 0.0

    while True:
        showOptions()
        Choice = int(input("Your choice: "))

        if Choice == 1:
            Duration = float(input("Insert pause duration (s): "))

        elif Choice == 2:
            print("Pausing for", Duration, "seconds.")
            time.sleep(Duration)
            print("Unpaused.")

        elif Choice == 0:
            print("Exiting program.")
            break

        print()

    print("\nProgram ending.")

main()