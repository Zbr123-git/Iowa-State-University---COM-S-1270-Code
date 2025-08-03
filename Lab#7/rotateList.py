#Zach Brower    7/18/2025
#Lab 7
#Creating a list that will rotate based on user input





def rotateList(list, rot):
    rotatedList = []
    amount = len(list)
    for i in range(amount):
        rotated = (i + rot) % amount
        rotatedList.append(list[rotated])
    print(rotatedList)









def main():
    def userList():
        userList = []
        userInput = ""
        while userInput != "*":
            userInput = input("Please input your list of integers, '*' when finished: ")
            userList.append(userInput)
        return(userList[:-1:])
    intergerList = userList()
    rot = int(input("Enter and integer: "))
    answer = rotateList(intergerList, rot)
    print(rotateList)





if __name__ == "__main__":
    main()