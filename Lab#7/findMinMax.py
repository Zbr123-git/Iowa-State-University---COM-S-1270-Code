#Zach Brower    7/17/2025
#Lab 7
#Find the maximum and minimum from user input


def findMax(x):
    y = x[0]
    for i in range(1, len(x)):
        if y < x[i]:
            y = x[i]
    return(y)


def findMin(x):
    y = x[0]
    for i in range(1, len(x)):
        if y > x[i]:
            y = x[i]
    return(y)

def main():
    def userList():
        userList = []
        userInput = ""
        while userInput != "*":
            userInput = input("Please input your list of integers, '*' when finished: ")
            userList.append(userInput)
        return(userList[:-1:])
    integerList = userList()
    convertedList = ([int(numbers) for numbers in integerList])
    minimum = findMin(convertedList)
    print(f"The minimum is:", minimum)
    maximum = findMax(convertedList)
    print(f"The maximum is:", maximum)
    
if __name__ == "__main__":
    main()