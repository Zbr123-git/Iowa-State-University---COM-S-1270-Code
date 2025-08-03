#Zach Brower    7/18/2025
#Lab 7 
# Creating a list to take a number and list from user input and putting the number at the end


def endNum(list, number): 
    count = 0
    newList = []
    for i in list:
        if i != number:
            newList.append(i)
    for i in list:
        if i == number:
            newList.append(i)
    return(newList)





def main():
    def userList():
        userList = []
        userInput = ""
        while userInput != "*":
            userInput = input("Please input your list of integers, '*' when finished: ")
            userList.append(userInput)
        return(userList[:-1:])
    integerList = userList()
    num = input("Enter an integer: ")
    answer = endNum(integerList, num)
    print(answer)



if __name__ == "__main__":
    main()