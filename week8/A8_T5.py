import A8_T5_Lib

def showOptions():
    print("Options:")
    print("1 - Login")
    print("2 - Register")
    print("0 - Exit")

def userMenu(PUser):
    while True:
        print("Options:")
        print("1 - View profile")
        print("2 - Change password")
        print("0 - Logout")

        Choice = int(input("Your choice: "))

        if Choice == 1:
            print("User ID:", PUser[0])
            print("Username:", PUser[1])

        elif Choice == 2:
            print("Not implemented.")

        elif Choice == 0:
            print("Logging out.")
            break

        print()

def main():
    print("Program starting.")

    while True:
        showOptions()
        Choice = int(input("Your choice: "))

        if Choice == 1:
            Username = input("Insert username: ")
            Password = input("Insert password: ")

            User = A8_T5_Lib.login(Username, Password)

            if User != None:
                print("Login successful!")
                userMenu(User)
            else:
                print("Login failed!")

        elif Choice == 2:
            Username = input("Insert username: ")
            Password = input("Insert password: ")

            A8_T5_Lib.register(Username, Password)
            print("User registration completed!")

        elif Choice == 0:
            print("Exiting program.")
            break

        print()

    print("\nProgram ending.")

main()