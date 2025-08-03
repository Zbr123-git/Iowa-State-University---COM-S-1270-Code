#Zach Brower    7/20/2025
#Lab 8
#Printing a list of student data from other txt files










def findAverage(scores, student):
    masterGrade = []
    calculatedGrade = {}
    next(student)
    #line = student.readline()
    # print(items)
    for i in student:
        studentId = i.split()
        studentIdNumber = studentId[0]
        studentName = " ".join(studentId[1:])
        if studentIdNumber not in calculatedGrade:
            calculatedGrade[studentIdNumber] = {
                "name": studentName,
                "scores": []
            }
        scores.seek(0)
        scores.readline()
        #calculatedGrade.append(i)
        #print(i)
        #print(studentId[0])
        for r in scores:
            labScoresId = r.split()
            #print(r)
            #print(labScores[0])
            if studentIdNumber == labScoresId[0]:
                score = int(labScoresId[-1].strip())
                # key = (studentIdNumber, studentName)
                # if key not in calculatedGrade:
                #     calculatedGrade[key] = {
                #         'scores': [],
                #         'total': 0,
                #         'count': 0
                #     }
                
                calculatedGrade[studentIdNumber]["scores"].append(score)
                # calculatedGrade[key]['total'] += score
                # calculatedGrade[key]['count'] += 1
                #studentName = studentId[1:]
                #calculatedGrade.append(studentName)
                #print(studentName)
                #studentIdNumber = studentId[0:]
                #print(studentIdNumber)
                #calculatedGrade.append(labScoresId[-1::])
                #print(labScoresId[3])
                # intLabScores = int(labScoresId[-1].strip())
                #calculatedGrade.append(intLabScores)
        #         if (studentIdNumber, studentName) not in calculatedGrade:
        #             calculatedGrade[studentIdNumber, studentName] = []
        #         calculatedGrade[(studentIdNumber, studentName)].append(intLabScores)
    for (studentId), studentData in calculatedGrade.items():
        scoresList = studentData["scores"]
        total = sum(scoresList)
        count = len(scoresList)
        average = total / count if count > 0 else 0
        print(f"{studentId}{studentData['name']},{count},{total},{average:.2f}")
        #     total = sum(scoreList)
        #     average = total / len(scoreList)
            #print(average)
                
                        
                #print(intLabScores)
    # print(calculatedGrade)
    # for studentId, scoreList in calculatedGrade.items():
    #     print(scoreList)

            
        #line = scores.readline()










def main():
    with open("students.txt", "r") as studentsFile, open("scores.txt", "r") as scores:
        average = findAverage(scores, studentsFile)
        #print(studentsFile)


if __name__ == "__main__":
    main()