import math
import svgwrite
from svgwrite.shapes import Rect, Circle, Polygon

def showOptions():
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Draw hexagon")
    print("4 - Save svg")
    print("0 - Exit")

def drawSquare(PDwg):
    print("Insert square")
    X = float(input("- Left edge position: "))
    Y = float(input("- Top edge position: "))
    Side = float(input("- Side length: "))
    Fill = input("- Fill color: ")
    Stroke = input("- Stroke color: ")

    PDwg.add(Rect(
        insert=(X, Y),
        size=(Side, Side),
        fill=Fill,
        stroke=Stroke
    ))

def drawCircle(PDwg):
    print("Insert circle")
    X = float(input("- Middle point X: "))
    Y = float(input("- Middle point Y: "))
    Radius = float(input("- Radius: "))
    Fill = input("- Fill color: ")
    Stroke = input("- Stroke color: ")

    PDwg.add(Circle(
        center=(X, Y),
        r=Radius,
        fill=Fill,
        stroke=Stroke
    ))

def drawHexagon(PDwg):
    print("Insert hexagon details:")
    X = float(input("Middle point X: "))
    Y = float(input("Middle point Y: "))
    Apothem = float(input("Apothem length: "))
    Fill = input("Insert fill: ")
    Stroke = input("Insert stroke: ")

    Radius = Apothem / math.cos(math.radians(30))
    Points = []

    for Angle in range(-60, 300, 60):
        Radians = math.radians(Angle)

        PointX = X + Radius * math.cos(Radians)
        PointY = Y + Radius * math.sin(Radians)

        Points.append((round(PointX), round(PointY)))

    PDwg.add(Polygon(
        points=Points,
        fill=Fill,
        stroke=Stroke
    ))

def saveSvg(PDwg):
    Filename = input("Insert filename: ")
    print(f'Saving file to "{Filename}"')
    Proceed = input("Proceed (y/n)?: ")

    if Proceed == "y":
        PDwg.filename = Filename
        PDwg.save(pretty=True, indent=2)
        print("Vector saved successfully!")

def main():
    print("Program starting.")
    Dwg = svgwrite.Drawing()

    while True:
        showOptions()
        Choice = int(input("Your choice: "))

        if Choice == 1:
            drawSquare(Dwg)

        elif Choice == 2:
            drawCircle(Dwg)

        elif Choice == 3:
            drawHexagon(Dwg)

        elif Choice == 4:
            saveSvg(Dwg)

        elif Choice == 0:
            print("Exiting program.")
            break

        print()

    print("\nProgram ending.")

main()