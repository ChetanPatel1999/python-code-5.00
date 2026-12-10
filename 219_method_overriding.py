#method overriding and super() method use
class A:
    def display(self):
        print("class A display is called")

class B(A):
    def show(self):
        print("class B show is called")
        self.display()
        super().display()
    def display(self):
        print("class B display is called")    

o1=B()
o1.display()    
o1.show()