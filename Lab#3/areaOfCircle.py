#Zach Brower    6/25/2025
#Lab 2
#Calculation for area of a circle

import math

def area(radius):
#CITATION - URL: https://www.thoughtco.com/perimeter-and-surface-area-formulas-604147
#CITATION - Author: Helmenstine, Anne Marie, Ph.D
#CITATION - Date Written: 4/05/2023
#CITATION - Date Accessed: 6/25/2025
    return math.pi * (radius ** 2)

def main():
    radius = int(input("Radius: "))
    answer = area(radius, math.pi)
    print("The result of the area is:", answer)

if __name__ == "__main__":
    main()