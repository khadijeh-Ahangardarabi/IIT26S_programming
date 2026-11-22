
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def readConfig(filename: str, Rotors: list[str]) -> str:
    filehandler = open(filename, "r", encoding="UTF-8")

    Reflector = ""

    Line = filehandler.readline()

    while Line != "":
        Row = Line.strip()

        if Row.startswith("Rotor"):
            Columns = Row.split(":")
            Rotors.append(Columns[1].strip())

        elif Row.startswith("Reflector"):
            Columns = Row.split(":")
            Reflector = Columns[1].strip()

        Line = filehandler.readline()

    filehandler.close()

    return Reflector


def rotateRotors(Positions: list[int]) -> None:
    Positions[2] += 1

    if Positions[2] >= 26:
        Positions[2] = 0
        Positions[1] += 1

        if Positions[1] >= 26:
            Positions[1] = 0
            Positions[0] += 1

            if Positions[0] >= 26:
                Positions[0] = 0


def forwardPass(letter: str, Rotors: list[str],
                Positions: list[int]) -> str:

    for i in range(3):
        position = Positions[i]

        index = ALPHABET.find(letter)
        index = (index + position) % 26

        letter = Rotors[i][index]

        index = ALPHABET.find(letter)
        index = (index - position) % 26

        letter = ALPHABET[index]

    return letter


def reversePass(letter: str, Rotors: list[str],
                Positions: list[int]) -> str:

    for i in range(2, -1, -1):
        position = Positions[i]

        index = ALPHABET.find(letter)
        index = (index + position) % 26

        letter = ALPHABET[Rotors[i].find(ALPHABET[index])]

        index = ALPHABET.find(letter)
        index = (index - position) % 26

        letter = ALPHABET[index]

    return letter


def encryptLetter(letter: str, Rotors: list[str],
                  Reflector: str,
                  Positions: list[int]) -> str:

    letter = forwardPass(letter, Rotors, Positions)

    index = ALPHABET.find(letter)
    letter = Reflector[index]

    letter = reversePass(letter, Rotors, Positions)

    return letter


def encryptText(text: str, Rotors: list[str],
                Reflector: str) -> str:

    Positions: list[int] = [0, 0, 0]

    result = ""

    for letter in text:
        if letter in ALPHABET:
            encrypted = encryptLetter(
                letter, Rotors, Reflector, Positions
            )

            result += encrypted

            rotateRotors(Positions)

        else:
            result += letter

    Positions.clear()

    return result


def main() -> None:
    Rotors: list[str] = []

    filename = input("Insert config(filename): ")

    Reflector = readConfig(filename, Rotors)

    plugs = input("Insert plugs (y/n)?: ")

    if plugs.lower() == "y":
        print("No extra plugs implemented.")
    else:
        print("No extra plugs inserted.")

    print("Enigma initialized.")

    while True:
        text = input("\nInsert row (empty stops): ")

        if text == "":
            break

        text = text.upper()

        result = ""

        for letter in text:
            if letter in ALPHABET:
                Positions: list[int] = [0, 0, 0]

                encrypted = encryptText(
                    letter, Rotors, Reflector
                )

                result += encrypted

                print('Character "{}" illuminated as "{}"'.format(
                    letter, encrypted
                ))
            else:
                result += letter

        print('Converted row - "{}".'.format(result))

    Rotors.clear()

    print("\nEnigma closing.")


main()
