class student:
    def __init__(self, name , rno , per): # parameterized constructor
        self.name=name
        self.rno=rno
        self.per=per

    def getStudent(self):
       print("student Info :") 
       print("name : ",self.name)    
       print("rno : ",self.rno)    
       print("per : ",self.per)    
       print("-----------------")


s1=student("ram",101,67.89)
s1.getStudent()