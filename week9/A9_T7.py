
import sys
import os

def showHelp() -> None:
    print("Usage: python A9_T7.py source_file destination_file")
    return None

def copyFile(PSrcFile: str, PDstFile: str) -> None:
    Proceed = False

    if os.path.exists(PDstFile):
        Answer = input('Destination file exists. Overwrite(y/n)?: ')

        if Answer.lower() == "y":
            Proceed = True
    else:
        Proceed = True

    if Proceed:
        try:
            SrcFile = open(PSrcFile, "r", encoding="utf-8")
            Content = SrcFile.read()
            SrcFile.close()

            DstFile = open(PDstFile, "w", encoding="utf-8")
            DstFile.write(Content)
            DstFile.close()

            print('Copying file "{}" to "{}".'.format(PSrcFile, PDstFile))

        except OSError:
            print("Error! Couldn't copy file.")
            sys.exit(-1)

    return None

def main() -> None:
    print("Program starting.")

    if len(sys.argv) == 3:
        SrcFile = sys.argv[1]
        DstFile = sys.argv[2]

        print('Source file "{}"'.format(SrcFile))
        print('Destination file "{}"'.format(DstFile))

        copyFile(SrcFile, DstFile)

    else:
        print("Invalid amount of arguments.")
        showHelp()

    print("Program ending.")
    return None

main()
