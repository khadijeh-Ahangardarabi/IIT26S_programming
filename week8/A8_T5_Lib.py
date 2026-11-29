import hashlib

# Using the filename from the example.
FILENAME = "credentials.txt"

def hashPassword(PPassword):
    # MD5 is used only because the assignment requires it.
    return hashlib.md5(PPassword.encode()).hexdigest()

def readUsers():
    Users = []

    File = open(FILENAME, "a")
    File.close()

    File = open(FILENAME, "r")

    for Line in File:
        if Line.strip() != "":
            Users.append(Line.strip().split(";"))

    File.close()
    return Users

def register(PUsername, PPassword):
    Users = readUsers()
    UserID = len(Users)
    Password = hashPassword(PPassword)

    File = open(FILENAME, "a")
    File.write(f"{UserID};{PUsername};{Password}\n")
    File.close()

def login(PUsername, PPassword):
    Users = readUsers()
    Password = hashPassword(PPassword)

    for User in Users:
        if User[1] == PUsername and User[2] == Password:
            return User

    return None