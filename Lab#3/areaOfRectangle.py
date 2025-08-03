#Zach Brower    6/25/2055  
#Lab 3
#Prompt to create a rectangle

def area(length, height):
#CITATION - URL: https://www.thoughtco.com/definition-of-area-2312366
#CITATION - Author: Russell, Deb
#CITATION - Date Written: 4/16/2025
#CITATION - Date Accessed: 6/25/2025
    return length * height

def main():
    length = int(input("Length: "))
    height = int(input("Height: "))
    answer = area(length, height)
    print("The result of the area is:", answer)

if __name__ == "__main__":
    main()