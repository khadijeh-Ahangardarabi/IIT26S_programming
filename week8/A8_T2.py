import A8_T2_Lib

def showOptions():
    print("Options:")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("0 - Exit")

def askChoice():
    return int(input("Your choice: "))

def askValue(PPrompt):
    return float(input(PPrompt))

def main():
    print("Program starting.")

    while True:
        showOptions()
        Choice = askChoice()

        if Choice == 1:
            A = askValue("Insert first addend value: ")
            B = askValue("Insert second addend value: ")
            print(A, "+", B, "=", A8_T2_Lib.add(A, B))

        elif Choice == 2:
            A = askValue("Insert minuend value: ")
            B = askValue("Insert subtrahend value: ")
            print(A, "-", B, "=", A8_T2_Lib.subtract(A, B))

        elif Choice == 3:
            A = askValue("Insert multiplicant value: ")
            B = askValue("Insert multiplier value: ")
            print(A, "*", B, "=", A8_T2_Lib.multiply(A, B))

        elif Choice == 4:
            A = askValue("Insert dividend value: ")
            B = askValue("Insert divisor value: ")

            if B != 0:
                print(A, "/", B, "=", A8_T2_Lib.divide(A, B))
            else:
                print("Cannot divide by zero.")

        elif Choice == 0:
            print("Exiting program.")
            break

        print()

    print("\nProgram ending.")

main()