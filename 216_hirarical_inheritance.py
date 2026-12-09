class student:
    def setStudent(self,name,rno,fees):
        self.name=name
        self.rno=rno
        self.fees=fees
    def displayStudent(self):
        print("student info : ")
        print("name : ",self.name)
        print("rno : ",self.rno)
        print("fees : ",self.fees)

class EngStd(student):
    def setEng(self,sem,branch):
        self.sem=sem
        self.branch=branch
    def displayEng(self):
        print("sem : ",self.sem)    
        print("branch : ",self.branch)
        print("---------------------")    

class MediStd(student):
    def setMedi(self,prof,speci):
        self.prof=prof
        self.speci=speci
    def displayMedi(self):
        print("prof : ",self.prof)    
        print("speci : ",self.speci)
        print("---------------------")  



e1=EngStd()
e1.setStudent("ram",101,60000)
e1.setEng("5","CS")
e1.displayStudent()
e1.displayEng()


e2=MediStd()
e2.setStudent("shyam",102,80000)
e2.setMedi("3","ortho")
e2.displayStudent()
e2.displayMedi()