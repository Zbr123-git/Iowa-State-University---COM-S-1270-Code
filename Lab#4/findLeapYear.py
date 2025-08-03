#Zach Brower    7/2/2025
#Lab 4
#Writing a function to find if a year is a leap year based on user input


def findLeapyear(year):
    
    if year % 4 == 0:
        if year % 100 != 0 or year % 400 == 0:
            return True
        return False


def main(): 
    year = int(input("Enter the year as an integer: "))
    if findLeapyear(year) == True:
        print("YES")
    if findLeapyear(year) == False: 
        print("NO")
                

if __name__ == "__main__":
    main()