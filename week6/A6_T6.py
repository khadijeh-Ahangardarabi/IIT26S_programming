
LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def cipherText(text: str) -> str:
    ciphered_text = ""

    for character in text:
        if character in LOWER_ALPHABETS:
            position = LOWER_ALPHABETS.find(character)
            new_position = (position + 13) % 26
            ciphered_text += LOWER_ALPHABETS[new_position]

        elif character in UPPER_ALPHABETS:
            position = UPPER_ALPHABETS.find(character)
            new_position = (position + 13) % 26
            ciphered_text += UPPER_ALPHABETS[new_position]

        else:
            ciphered_text += character

    return ciphered_text


def writefile(destinationfile: str, content: str) -> None:
    filehandler = open(destinationfile, "w", encoding="UTF-8")
    filehandler.write(content)
    filehandler.close()


def main():
    print("Program starting.")
    print()
    print("Collecting plain text rows for ciphering.")

    content = ""
    Row = input("Insert row(empty stops): ")

    while Row != "":
        content += Row + "\n"
        Row = input("Insert row(empty stops): ")

    ciphered_text = cipherText(content)

    print()
    print("#### Ciphered text ####")
    print(ciphered_text)
    print("#### Ciphered text ####")

    filename = input("Insert filename to save: ")

    writefile(filename, ciphered_text)

    print("Ciphered text saved!")
    print("Program ending.")


main()
