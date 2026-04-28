class Question:
    qns=[]
    counter=1
    def __init__(self,text,answer):
        self.qId=Question.counter
        Question.counter+=1
        self.text=text
        self.answer=answer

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
        if username not in AdminService.admins:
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

ad=AdminService()

print("Welcome to online student portal")
print("Select your role")
print("1.Admin\n2.Examiner\n3.Student")
role=int(input())
if(role==1):
    print("1.Signup or 2.login?")
    ans=int(input())
    if ans==1:
        ad.signup()
    else:
        ad.login()
elif(role==2):
    ExaminerService.addQuestions()
elif(role==3):
    pass
else:
    print("Invalid selection.")
