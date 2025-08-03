#Zach Brower    6/29/2025
#Lab 3
#Finding interations of a square root via user input

#CITATION - URL: https://www.cuemath.com/algebra/square-root-of-2/
#CITATION - Date Accessed: 6/29/2025


#((x/y)+y)/2
#y = ((x / y) + y)/2




def main():
    x = int(input("Input an  integer to calculate square root of:" ))
    iterations = int(input("Input an integer for iterations:" ))
    y = (x + 1) / 2
    print("Square root of", x, "is", y)
    for i in range(iterations):
        y = ((x / y) + y)/2
        print(f"Iteration {i+1}: {y}")

    print(f"Sqaure root of {x} after {iterations} iterations:", y)

if __name__ == "__main__":
     main()