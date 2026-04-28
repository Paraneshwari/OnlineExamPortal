from Question.py import Question 
class ExaminerService():
    def addQuestions(self):
        print("Add Questions")
        print("Enter no. of questions to be created")
        qns=int(input())
        for j in range(qns):
            print("Enter the question")
            qn=input()
            print("Enter the answer")
            ans=input()
            qn=Question(qn,ans)
            Question.qns.append(qn)
        print("Questions added successfully")

    
    def enrollStudents(self):
        print("Enroll Studnets")
        print("Enter student Id")
        sId=input()
        print("Enter exam Id")
        examId=input()
        

