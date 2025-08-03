#Zach Brower    6/29/2025  
#Lab 3
#Input to find perimeter of a rectangle

def perimeter(length, width):
#CITATION - URL: https://www.thoughtco.com/perimeter-and-surface-area-formulas-604147
#CITATION - Author: Helmenstine, Anne Marie, Ph.D
#CITATION - Date Written: 4/25/2023
#CITATION - Date Accessed: 6/25/2025
    return 2 * (length + width)

def main():
    length = int(input("Length: "))
    width = int(input("Width: "))
    answer = perimeter(length, width)
    print("The result of the Perimeter is:", answer)

if __name__ == "__main__":
    main()