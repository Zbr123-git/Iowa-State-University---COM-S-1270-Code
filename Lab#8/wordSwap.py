#Zach Brower    7/21/2025
#Lab 8



import random



def main():
    wordDic = {}
    inputSentence = input("Enter a complete multi-word sentence: ")
    splitSentence = inputSentence.split()
    #print(inputSentence)
    appliedWords = splitSentence.copy()
    random.shuffle(appliedWords)
    for i in range(len(splitSentence)):
        wordDic[splitSentence[i]] = appliedWords[i]


    print(wordDic)





if __name__ == "__main__":
    main()