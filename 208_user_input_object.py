#take object input from user
class employe:
    def setEmploye(self):
        print("enter employe info : ")
        self.name=input("enter name : ")
        self.salary=float(input("enter sallary : "))
    def getEmploye(self):
        print("Employe info : ");
        print("name : ",self.name)    
        print("salary : ",self.salary) 
        print("----------------------")   

e1=employe()
e2=employe()

e1.setEmploye()
e2.setEmploye()

e1.getEmploye()
e2.getEmploye()