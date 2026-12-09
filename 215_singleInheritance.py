class employe:
    def setEmployee(self, name, id):
        self.name = name
        self.id = id
    def displayEmployee(self):
        print("Employee Info : ")
        print("name : ", self.name)
        print("id : ", self.id)    

class programmer(employe):
    def setProgrammer(self, lang, project):
        self.lang = lang
        self.project = project
    def displayProgrammer(self):
        print("lang : ", self.lang)
        print("project : ", self.project)
        print("---------------------")

p1 = programmer()
p1.setEmployee("ram", 101)
p1.setProgrammer("Python", "Web App")
p1.displayEmployee()
p1.displayProgrammer()

p2 = programmer()
p2.setEmployee("shyam", 102)
p2.setProgrammer("Java", "Mobile App")
p2.displayEmployee()
p2.displayProgrammer()