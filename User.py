class User():
    def __init__(self):
        pass

class Student(User):
    def __init__(self,studentId,name,rollNo):
        super().__init__()
        self.studentId=studentId
        self.name=name
        self.rollNo=rollNo
    
class Admin(User):
    def __init__(self,adminId,name):
        super().__init__()
        self.adminId=adminId
        self.name=name
    
class Examiner(User):
    def __init__(self,examinerId,name):
        super().__init__()
        self.examinerId=examinerId
        self.name=name 
    

        
        