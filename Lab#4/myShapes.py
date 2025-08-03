#Zach Brower    7/2/2025
#Lab 4
#Combined shape functions

def rectangleArea(length, height):
#CITATION - URL: https://www.thoughtco.com/definition-of-area-2312366
#CITATION - Author: Russell, Deb
#CITATION - Date Written: 4/16/2025
#CITATION - Date Accessed: 6/25/2025
    return length * height

def areaOfRectangle():
    length = int(input("Length: "))
    height = int(input("Height: "))
    answer = rectangleArea(length, height)
    print("The result of the area is:", answer)


def perimeter(length, width):
#CITATION - URL: https://www.thoughtco.com/perimeter-and-surface-area-formulas-604147
#CITATION - Author: Helmenstine, Anne Marie, Ph.D
#CITATION - Date Written: 4/25/2023
#CITATION - Date Accessed: 6/25/2025
    return 2 * (length + width)

def perimeterOfRectangle():
    length = int(input("Length: "))
    width = int(input("Width: "))
    answer = perimeter(length, width)
    print("The result of the Perimeter is:", answer)


import math

def circleArea(radius):
#CITATION - URL: https://www.thoughtco.com/perimeter-and-surface-area-formulas-604147
#CITATION - Author: Helmenstine, Anne Marie, Ph.D
#CITATION - Date Written: 4/05/2023
#CITATION - Date Accessed: 6/25/2025
    return math.pi * (radius ** 2)

def areaOfCircle():
    radius = int(input("Radius: "))
    answer = circleArea(radius)
    print("The result of the area is:", answer)


import math

def circumference(radius):
#CITATION - URL: https://www.thoughtco.com/circumference-of-a-circle-4070689
#CITATION - Author: Helmenstine, Anne Marie, Ph.D.
#CITATION - Date Written: 04/05/2023
#CITATION - Date Accessed: 6/25/2025
    return 2 * math.pi * radius

def circumferenceOfCircle():
    radius = int(input("Radius: "))
    answer = circumference(radius)
    print("The result of the circumference is:", answer)

