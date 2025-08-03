#Zach Brower    7/18/2025
#Lab 7
#Find the median and mean of a randomly generated list

import random


def findMedian(randomList):
    #CITATION: 
    #URL: https://www.verywellmind.com/how-to-identify-and-calculate-the-mean-median-or-mode-2795785
    #AUTHOR: Cherry, Kendra, MSEd
    #DATE WRITTEN: 02/27/2024
    #DATE ACCESSED: 07/18/2025
    randomList.sort()
    if len(randomList) % 2 == 1:
        middle = len(randomList) // 2
        middleInteger = randomList[middle]
        return middleInteger
    else:
        middleOne = len(randomList) // 2 - 1
        middleTwo = len(randomList) // 2
        middleResult = (randomList[middleOne] + randomList[middleTwo]) / 2
        return middleResult
    
    


def findMean(randomList):
    #CITATION: 
    #URL: https://www.verywellmind.com/how-to-identify-and-calculate-the-mean-median-or-mode-2795785
    #AUTHOR: Cherry, Kendra, MSEd
    #DATE WRITTEN: 02/27/2024
    #DATE ACCESSED: 07/18/2025
    count = 0
    total = 0
    for i in randomList:
        total += i
        count += 1
    mean = total / count
    return mean

def generateInput():
    randomElements = []
    randomRange = random.randrange(200, 501)
    for i in range(randomRange):
        randomElements.append(random.randrange(1, 2001))
    return randomElements
        


def main():
    randomIntegers = generateInput()
    mean = findMean(randomIntegers)
    median = findMedian(randomIntegers)
    print("The mean is", mean)
    print("The median is", median)





if __name__ == "__main__":
    main()