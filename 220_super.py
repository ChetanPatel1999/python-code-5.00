class employe:
    def __init__(self, name, id):
        self.name = name
        self.id = id
    def displayEmployee(self):
        print("Employee Info : ")
        print("name : ", self.name)
        print("id : ", self.id)    

class programmer(employe):
    def __init__(self,name,id, lang, project):
        super().__init__(name,id)
        self.lang = lang
        self.project = project
    def displayProgrammer(self):
        print("lang : ", self.lang)
        print("project : ", self.project)
        print("---------------------")

p1 = programmer("ram",101,"JS","music player")
p1.displayEmployee()
p1.displayProgrammer()
