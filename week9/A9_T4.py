

TEMP_MIN = -273.15
TEMP_MAX = 10000

def collectCelsius() -> float:
    Feed = input("Insert Celsius: ")
    Celsius = float(Feed)

    if not (TEMP_MIN <= Celsius <= TEMP_MAX):
        raise Exception("{} temperature out of range.".format(Celsius))

    return Celsius

def main() -> None:
    print("Program starting.")

    try:
        Celsius = collectCelsius()
        print("You inserted {} °C".format(Celsius))
    except ValueError as Error:
        print("ValueError: {}".format(Error))
    except Exception as Error:
        print("Exception: {}".format(Error))

    print("Program ending.")
    return None

main()
