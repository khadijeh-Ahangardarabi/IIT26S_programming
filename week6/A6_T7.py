
LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

PROGRESS_FILE = "player_progress.txt"

PLACES = {
    0: "home",
    1: "Galba's palace",
    2: "Otho's palace",
    3: "Vitellius' palace",
    4: "Vespasian's palace"
}

SAMPLE_MESSAGE = """Cneg 0 - Lrne bs gur Sbhe Rzcrebef:

Va NQ 68, nsgre Areb'f qrngu, Ebzr cyhatrq vagb punbf.
Jvgu ab pyrne urve, gur rzcver fnj encvq cbjre fgehttyrf.
Tnyon gbbx gur guebar svefg, sbyybjrq ol Bgub, Ivgryyvhf, naq svanyyl Irfcnfvna,
rnpu onggyvat sbe pbageby va jung orpnzr gur Lrne bs gur Sbhe Rzcrebef."""


def cipherText(text: str) -> str:
    result = ""

    for character in text:
        if character in LOWER_ALPHABETS:
            position = LOWER_ALPHABETS.find(character)
            new_position = (position + 13) % 26
            result += LOWER_ALPHABETS[new_position]

        elif character in UPPER_ALPHABETS:
            position = UPPER_ALPHABETS.find(character)
            new_position = (position + 13) % 26
            result += UPPER_ALPHABETS[new_position]

        else:
            result += character

    return result


def readProgress(sourcefile: str) -> tuple:
    filehandler = open(sourcefile, "r", encoding="UTF-8")

    current_location = 0
    next_location = 1
    passphrase = "qvfpvcyvar"

    Row = filehandler.readline()

    while Row != "":
        values = Row.strip().split(";")

        if len(values) == 3:
            if values[0].isdigit() and values[1].isdigit():
                current_location = int(values[0])
                next_location = int(values[1])
                passphrase = values[2]

        Row = filehandler.readline()

    filehandler.close()

    return current_location, next_location, passphrase


def writefile(destinationfile: str, content: str) -> None:
    filehandler = open(destinationfile, "w", encoding="UTF-8")
    filehandler.write(content)
    filehandler.close()


def appendfile(destinationfile: str, content: str) -> None:
    filehandler = open(destinationfile, "a", encoding="UTF-8")
    filehandler.write(content + "\n")
    filehandler.close()


def initializeProgress() -> None:
    try:
        filehandler = open(PROGRESS_FILE, "r", encoding="UTF-8")
        filehandler.close()

    except FileNotFoundError:
        content = "current_location;next_location;passphrase\n"
        content += "0;1;qvfpvcyvar\n"
        writefile(PROGRESS_FILE, content)


def createSampleMessage(filename: str) -> None:
    writefile(filename, SAMPLE_MESSAGE + "\n")


def travel(current_location: int, next_location: int,
           ciphered_passphrase: str) -> None:

    plain_passphrase = cipherText(ciphered_passphrase)

    print("Travel starting.")
    print("Currently at {}.".format(PLACES[current_location]))
    print("Travelling to {}...".format(PLACES[next_location]))
    print("...Arriving to the {}.".format(PLACES[next_location]))
    print("Passing the guard at the entrance.")
    print('"{}!"'.format(plain_passphrase.capitalize()))
    print("Looking for the message in the palace...")

    message_filename = "{}_{}.gkg".format(
        next_location, ciphered_passphrase
    )

    try:
        filehandler = open(message_filename, "r", encoding="UTF-8")

    except FileNotFoundError:
        if next_location == 1:
            createSampleMessage(message_filename)
            filehandler = open(message_filename, "r", encoding="UTF-8")
        else:
            print("Message file not found: {}".format(message_filename))
            print("Travel ending.")
            return

    message = ""
    first_line = filehandler.readline().strip()

    message += first_line + "\n"

    Row = filehandler.readline()

    while Row != "":
        message += Row
        Row = filehandler.readline()

    filehandler.close()

    print("Ah, there it is! Seems cryptic.")

    # Save the first ciphered line in the progress file.
    appendfile(PROGRESS_FILE, first_line)

    print("[Game] Progress autosaved!")
    print("Deciphering Emperor's message...")

    plain_message = cipherText(message)

    output_filename = "{}-{}.txt".format(
        next_location, plain_passphrase
    )

    writefile(output_filename, plain_message)

    print("Looks like I've got now the plain version copy of the Emperor's message.")

    print("Time to leave...")

    if next_location < 4:
        next_passphrase = input(
            "Insert next palace passphrase (ciphered): "
        ).strip()

        if next_passphrase != "":
            new_progress = "{};{};{}".format(
                next_location,
                next_location + 1,
                next_passphrase
            )
            appendfile(PROGRESS_FILE, new_progress)

    print("Travel ending.")


def main():
    print("Program starting.")

    initializeProgress()

    current_location, next_location, passphrase = readProgress(
        PROGRESS_FILE
    )

    if next_location > 4:
        print("All four emperors' messages have been collected.")
        print("Program ending.")
        return

    travel(current_location, next_location, passphrase)

    print("Program ending.")


main()
