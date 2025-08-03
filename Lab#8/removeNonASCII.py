#Zach Brower    7/20/2025
#Lab 8
#Removing non - ASCII characters from a seperate file


def removeNonASCII(file):
    clean = []
    for i in file: 
        if ord(i) <= 127:
            clean.append(i)
    return clean


def readFile(importedFile):
    with open(importedFile, "r", encoding="utf-8") as file:
        return file.read()



def main():
    file = input("Input a .txt file name: ")
    createdFile = readFile(file)
    #print(createdFile)
    cleanFunction = removeNonASCII(createdFile)
    newFileName = file.replace(".txt", "_clean.txt")
    #print(cleanFunction)
    with open(newFileName, "w") as newFile:
        newFile.write(''.join(cleanFunction))




if __name__ == "__main__":
    main()