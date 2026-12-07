class employe:
    def setEmploye(self,name,salary):
        self.name=name
        self.salary=salary
    def getEmploye(self):
        print("Employe info : ");
        print("name : ",self.name)    
        print("salary : ",self.salary) 
        print("----------------------")   

e1=employe()
e2=employe()

e1.setEmploye("ram",12000)
e2.setEmploye("shyam",15000)

e1.getEmploye()
e2.getEmploye()



