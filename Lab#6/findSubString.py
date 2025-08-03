#Zach Brower    7/9/2025
#Lab 5


def findSubStringV3(string3):
    subString3 = input("Input a substring3: ")
    start = 0
    subLen = len(subString3)  
    while start <= len(string3) - subLen:
        if string3[start:start + subLen] == subString3:
            return start
        start += 1
    else:
        return -1
        
        

def findSubStringV2(string2):
    substring = input("Input substring 2: ")
    if substring in string2:
        return string2.index(substring)
    else:
        return -1

def findSubStringV1(string1):
    result = string1.find(input("Input substring: "))
    return result



def main():
    userString = input("Input a string: ")
    userString2 = input("Input a string 2: ")
    userString3 = input("Input a string 3: ")
    test1 = findSubStringV1(userString)
    test2 = findSubStringV2(userString2)
    test3 = findSubStringV3(userString3)
    print(test1)
    print(test2)
    print(test3)
        


if __name__ == "__main__":
    main()