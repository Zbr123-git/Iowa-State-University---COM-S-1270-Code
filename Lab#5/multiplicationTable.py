#Zach Brower    6/7/2025
#Lab 5
#Creating a multiplication talbe with user input

def multiplicationTable(x, y):

    maxNumber = y * y
    maxWidth = len(str(maxNumber))
    print("   ", end="")
    for i in range(x, y + 1):
        print(str(i).rjust(maxWidth), end=" ")
    print()
    for i in range(x, y + 1):
        print(repr(i).rjust(maxWidth), end=" ")
        for r in range(x, y + 1):
            print(str(i * r).rjust(maxWidth), end=' ')
        print()
    

def main():
    lowNum = int(input("Enter the low number as an integer: "))
    highNum = int(input("Enter the high number as an integer: "))
    table = multiplicationTable(lowNum, highNum)
    

if __name__ == "__main__":
    main()