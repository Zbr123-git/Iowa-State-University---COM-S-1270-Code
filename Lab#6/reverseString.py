#Zach Brower    7/9/2025
#Lab 5
#Creating reversed strings from user input with different methods

#Fifth reversed string
def reverseStringV5(string5):
    stringResult5 = []
    position = len(string5) - 1
    while position > -1:
        stringResult5.append(string5[position])
        position = position - 1
    return stringResult5

#Fourth reversed string
def reverseStringV4(string4):
    stringResult4 = []
    for char in string4:
        stringResult4.insert(0, char)
    return stringResult4

#Third reversed string
def reverseStringV3(string3):
    string3Result = ""
    for i in range(len(string3) -1, -1, -1):
        string3Result += string3[i]
    return (string3Result)

#Second reversed string
def reverseStringV2(string2):   
    stringResult = []
    for char in reversed(string2):
        stringResult.append(char)
    return (stringResult)

#Initial reversed string
def reverseStringV1(string):
    return string[:: -1]
    
#Call for user input
def main():
    userString = input("Please enter a string: ")
    userString2 = input("Please enter a string: ")
    userString3 = input("Please enter a string: ")
    userString4 = input("Please enter a string: ")
    userString5 = input("Please enter a string: ")
    userStringReversed1 = reverseStringV1(userString)
    print(userStringReversed1)
    userStringReversed2 = reverseStringV2(userString2)
    print("".join(userStringReversed2))
    userStringReversed3 = reverseStringV3(userString3)
    print(userStringReversed3)
    userStringReversed4 = reverseStringV4(userString4)
    print("".join(userStringReversed4))
    userStringReversed5 = reverseStringV5(userString5)
    print("".join(userStringReversed5))
                                          

if __name__ == "__main__":
    main()