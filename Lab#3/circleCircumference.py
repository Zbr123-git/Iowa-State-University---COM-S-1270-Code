#Zach Brower    6/29/2025
#Lab 3
#Formula for finding circumference of a circle

import math

def circumference(radius):
#CITATION - URL: https://www.thoughtco.com/circumference-of-a-circle-4070689
#CITATION - Author: Helmenstine, Anne Marie, Ph.D.
#CITATION - Date Written: 04/05/2023
#CITATION - Date Accessed: 6/25/2025
    return 2 * math.pi * radius

def main():
    radius = int(input("Radius: "))
    answer = circumference(radius)
    print("The reuslt of the circumference is:", answer)

if __name__ == "__main__":
    main()