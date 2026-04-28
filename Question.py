class Question:
    qns=[]
    counter=1
    def __init__(self,text,answer):
        self.qId=Question.counter
        Question.counter+=1
        self.text=text
        self.answer=answer

        