def writefile(filename : str,content: str) -> None:
    filehandler = open(filename, "w" , encoding="UTF-8")
    filehandler.write(content)
    filehandler.close()

def main():
    print("program starting.")
    firstname=input("Insert your first name:")
    lastname=input("Insert your last name:")
    content = "{}\n{}".format(firstname,lastname)
    filename =input("Insert filename:")
    writefile(filename,content)
    print("program ending.")
    return None

main()