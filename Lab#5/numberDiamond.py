#Zach Brower
#Lab 5
#Creating a number diamond with user input

def numberDiamond(x):
    for i in range(1, x + 1):
        print(" " * (x - i), end=" ")
        
        for r in range(1, i + 1):
            print (r, end=" ")
        print()
    
    for i in range(x -1, 0, -1):
        print(" " * (x - i), end=" ")
        
        for r in range(1, i + 1):
            print(r, end=" ")
        print()


def main():
    num = int(input("Please enter an integer: "))
    diamond = numberDiamond(num)

if __name__ == "__main__":
    main()  