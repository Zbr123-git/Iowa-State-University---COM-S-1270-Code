#Zach Brower
#Lab 5
#Creating a number pyramid with user input

def numberPyramid(x):
    for i in range(1, x + 1):
        print(" " * (x - i), end=" ")
        
        for r in range(1, i + 1):
            print (r, end=" ")
        print()
    pass


def main():
    num = int(input("Please enter an integer: "))
    pyramid = numberPyramid(num)

if __name__ == "__main__":
    main()  