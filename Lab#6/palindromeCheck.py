#Zach Brower    7/9/2025
#Lab 5

import reverseString



def palindromeCheckV2(string2):
    start = 0
    end = len(string2) - 1
    while start < end:
        if string2[start] != string2[end]:
            return False
        start += 1
        end -= 1
    return True



#palindrome check 1
def palindromeCheckV1(string1):
    check1 = reverseString.reverseStringV1(string1)
    return string1 == check1

#main input function
def main():
    userString = input("Enter a string: ")
    userString2 = input("Enter a string: ")
    palindromeCheck1 = palindromeCheckV1(userString)
    if palindromeCheck1:
        print("Is palindrome")
    else: 
        print("Is not palindrome")
    palindromeCheck2 = palindromeCheckV2(userString2)
    if palindromeCheck2:
        print("Is palindrome")
    else: print("Is not palindrome")


if __name__ == "__main__":
    main()