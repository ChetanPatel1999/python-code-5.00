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


class  programmerManager(programmer):
    def setProgrammerManager(self, teamSize, exp):
        self.teamSize = teamSize
        self.exp = exp
    def displayProgrammerManager(self):
        print("teamSize : ", self.teamSize)
        print("exp : ", self.exp)
        print("---------------------")


pm1 = programmerManager()
pm1.setEmployee("ram", 101)
pm1.setProgrammer("Python", "Web App")
pm1.setProgrammerManager(5, 10)
pm1.displayEmployee()
pm1.displayProgrammer()
pm1.displayProgrammerManager()
