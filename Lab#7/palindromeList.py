#Zach Brower    7/18/2025
#Lab 7
#Checking if a list from user input is a palindrome list








def palindromeList(list):
    for i in list:
        if list == list[::-1]:
            return True
        return False


def main():
    def userList():
        userList = []
        userInput = ""
        while userInput != "*":
            userInput = input("Please input your list of strings, '*' when finished: ")
            userList.append(userInput)
        return(userList[:-1:])
    stringList = userList()
    trueFalse = palindromeList(stringList)
    print(trueFalse)




if __name__ == "__main__":
    main()