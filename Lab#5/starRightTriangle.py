#Zach Brower    7/6/2025
#Lab 5
#Creating a star triangle with user input


def starRightTriangle(number):
    for i in range(number + 1):
        print("*" * i)
    print()
    pass

def main():
    num = int(input("Enter an integer: "))
    star = starRightTriangle(num)


if __name__ == "__main__":
    main()  