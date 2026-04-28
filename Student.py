class Student:
    students={}
    def __init__(self,studentId,name,rollNo):
        self.studentId=studentId
        self.name=name 
        self.rollNo=rollNo
        self.enrolled=[]
    
    def signup(self):
        print("enter your username")
        username=input()
        print("enter your password")
        password=input()
        if username in Student.students:
            print("Student already exists")
            return 
        else:
            Student.students[username]=password
            print("Successfully signed up. Login to continue")
            self.login()
    
    def login(self):
        print("Welcome to login")
        print("Enter your username")
        username=input()
        print("Enter your password")
        password=input()
        if username not in Student.students:
            print("User does not exist")
            return 
        elif Student.students[username]!=password:
            print("Password incorrect")
            return
        else:
            print("Successfully logged in!")
            print("Exams available")
            if self. 