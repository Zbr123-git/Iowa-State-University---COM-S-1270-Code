#Zach Brower
#Lab 5
#Creating a same side triangle with user input

def sameNumberTriangle(x):
    for i in range(x + 1):
        for r in range(1, i + 1):
            print(i, end=" ")
        print()
    


def main():
    num = int(input("Please input an integer: "))
    triangle = sameNumberTriangle(num)


if __name__ == "__main__":
    main()