from Exam.py import Exam 
from Question.py import Question
import random 

class AdminService():
    admins={}

    def signup(self):
        print("enter your username")
        username=input()
        print("enter your password")
        password=input()
        if username in AdminService.admins:
            print("User already exists")
            return 
        else:
            AdminService.admins[username]=password
            print("Successfully signed up. Login to continue")
            self.login()
    
    def login(self):
        print("Welcome to login")
        print("Enter your username")
        username=input()
        print("Enter your password")
        password=input()
        if username not in admins:
            print("User does not exist")
            return 
        elif self.admins[username]!=password:
            print("Password incorrect")
            return
        else:
            self.createExam()
    
    def createExam(self):
        print("Create exam")
        print("----------------------")
        print("Enter examid")
        examid=input()
        print("Enter title")
        title=input()
        print("Enter totalMarks")
        total=float(input())
        print("Enter no. of questions to be added")
        qn=int(input())
        if qn>len(Question.qns):
            print("Not enough questions available")
            return
        l=[]
        for i in range(qn):
            idx=random.randint(1,len(Question.qns))
            l.append(Question.qns[i])
        exam=Exam(examid,title,total,l)
        print("Exam created successfully")
        Exam.exams.append(exam)
        return
    
