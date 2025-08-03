#Zach Brower    7/20/2025
#Lab 8 
#Creating a txt file showing the total word counts using a imported separate imported txt file



def outputAnalysis(dic, name):
    sortedItems = sorted(dic.items())
    finishedOutput = name.replace(".txt", "_analysis.txt")
    #with open(finishedBook, "w") as finished:
    # finishedDic = {i: [i] for i in dic}
    # print(finishedDic)
    with open (finishedOutput, "w") as finished:
        for word, count in sortedItems:
            finished.write(f"{word} {count}\n")




def analyzeBook(book):
    with open(book, "r") as newBook:
        count = {}
        for line in newBook:
            for word in line.split():
            # remove punctuation
                word = word.replace('_', '').replace('"', '').replace(',', '').replace('.', '')
                word = word.replace('-', '').replace('?', '').replace('!', '').replace("'", "")
                word = word.replace('(', '').replace(')', '').replace(':', '').replace('[', '')
                word = word.replace(']', '').replace(';', '')
                # ignore case
                word = word.lower()
                # ignore numbers
                if word.isalpha():
                    if word in count:
                        count[word] = count[word] + 1
                    else:
                        count[word] = 1
        keys = list(count.keys())
        keys.sort()
        #save the word count analysis to a file
    # finishedBook = book.replace(".txt", "_analysis.txt")
    # with open(finishedBook, "w") as out:
    #     for word in keys:
    #         out.write(word + " " + str(count[word]))
    #         #out.write('\n')
    return count
    # return finishedBook




def main():
    bookInput = input("Enter a .txt file: ")
    completedAnalysis = analyzeBook(bookInput)
    #print(completedAnalysis)
    finalCount = outputAnalysis(completedAnalysis, bookInput)






if __name__ == "__main__":
    main()