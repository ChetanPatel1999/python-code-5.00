class student:
    def __init__(self): # non parameterized constructor
        self.name=input("enter name : ")
        self.rno=int(input("enter rno :"))
        self.per=float(input("enter percentage : "))

    def getStudent(self):
       print("student Info :") 
       print("name : ",self.name)    
       print("rno : ",self.rno)    
       print("per : ",self.per)    
       print("-----------------")


s1=student()
s1.getStudent()