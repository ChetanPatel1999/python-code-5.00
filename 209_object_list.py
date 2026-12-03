#object list 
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


n=int(input("enter how many employe you want to store : "))#100
employesList=[]

#create employe type object
for i in range(n):
    employesList.append(employe())

#set data in employe objects
for emp in employesList:
    emp.setEmploye()

#get data from emplye objects.
for emp in employesList:
    emp.getEmploye()    

